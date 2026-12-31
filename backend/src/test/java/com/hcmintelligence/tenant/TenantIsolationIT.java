package com.hcmintelligence.tenant;

import static org.assertj.core.api.Assertions.assertThat;
import static org.assertj.core.api.Assertions.assertThatThrownBy;

import java.util.UUID;

import com.hcmintelligence.TestcontainersConfiguration;
import com.hcmintelligence.database.AppRoleCredentials;
import com.zaxxer.hikari.HikariDataSource;
import org.flywaydb.core.Flyway;
import org.junit.jupiter.api.AfterAll;
import org.junit.jupiter.api.BeforeAll;
import org.junit.jupiter.api.BeforeEach;
import org.junit.jupiter.api.Test;
import org.springframework.jdbc.core.JdbcTemplate;
import org.springframework.jdbc.datasource.DataSourceTransactionManager;
import org.springframework.transaction.support.TransactionTemplate;
import org.testcontainers.junit.jupiter.Container;
import org.testcontainers.junit.jupiter.Testcontainers;
import org.testcontainers.postgresql.PostgreSQLContainer;

/**
 * Reference tenant isolation suite. Runs the real migrations as the owner, gives hcm_app its login
 * through the production code path, and attacks a forced-RLS table as hcm_app through an application pool of one
 * connection, so pooled reuse is always exercised.
 */
@Testcontainers
class TenantIsolationIT {

	@Container
	static final PostgreSQLContainer POSTGRES = new PostgreSQLContainer(TestcontainersConfiguration.POSTGRES);

	static final TenantId A = new TenantId(UUID.randomUUID());

	static final TenantId B = new TenantId(UUID.randomUUID());

	static HikariDataSource owner;

	static HikariDataSource app;

	static JdbcTemplate appJdbc;

	static TenantTransactions tenants;

	@BeforeAll
	static void setUp() throws Exception {
		// Flyway needs more than one connection; the application pool has exactly one, so reuse is always exercised.
		owner = pool(POSTGRES.getUsername(), POSTGRES.getPassword(), 4);
		Flyway.configure().dataSource(owner).load().migrate();
		new JdbcTemplate(owner).execute("""
				CREATE TABLE core.rls_probe (
				  id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
				  tenant_id uuid NOT NULL,
				  note text NOT NULL);
				ALTER TABLE core.rls_probe ENABLE ROW LEVEL SECURITY;
				ALTER TABLE core.rls_probe FORCE ROW LEVEL SECURITY;
				CREATE POLICY tenant_isolation ON core.rls_probe
				  USING (tenant_id = NULLIF(current_setting('app.tenant_id', true), '')::uuid)
				  WITH CHECK (tenant_id = NULLIF(current_setting('app.tenant_id', true), '')::uuid);
				""");
		AppRoleCredentials.apply(owner, "test-only-app-password".toCharArray());
		app = pool(AppRoleCredentials.APP_ROLE, "test-only-app-password", 1);
		appJdbc = new JdbcTemplate(app);
		tenants = new TenantTransactions(appJdbc, new TransactionTemplate(new DataSourceTransactionManager(app)));
	}

	@AfterAll
	static void tearDown() {
		app.close();
		owner.close();
	}

	static HikariDataSource pool(String user, String password, int size) {
		HikariDataSource ds = new HikariDataSource();
		ds.setJdbcUrl(POSTGRES.getJdbcUrl());
		ds.setUsername(user);
		ds.setPassword(password);
		ds.setMaximumPoolSize(size);
		return ds;
	}

	@BeforeEach
	void seed() {
		new JdbcTemplate(owner).execute("TRUNCATE core.rls_probe");
		for (TenantId t : new TenantId[] { A, B }) {
			tenants.inTenant(t, jdbc -> jdbc.update("INSERT INTO core.rls_probe (tenant_id, note) VALUES (?, ?)",
					t.value(), "row of " + t));
		}
	}

	static Integer count(JdbcTemplate jdbc) {
		return jdbc.queryForObject("SELECT count(*) FROM core.rls_probe", Integer.class);
	}

	@Test
	void tenantSeesOnlyItsOwnRows() {
		assertThat(tenants.<Integer>inTenant(A, TenantIsolationIT::count)).isEqualTo(1);
		assertThat(tenants.<UUID>inTenant(A, j -> j.queryForObject("SELECT tenant_id FROM core.rls_probe", UUID.class)))
			.isEqualTo(A.value());
	}

	@Test
	void noTenantContextSeesNothing() {
		assertThat(count(appJdbc)).isZero();
	}

	@Test
	void tenantContextDoesNotLeakToNextUseOfPooledConnection() {
		tenants.inTenant(A, TenantIsolationIT::count);
		assertThat(count(appJdbc)).isZero();
	}

	@Test
	void cannotInsertRowsForAnotherTenant() {
		assertThatThrownBy(() -> tenants.inTenant(A, j -> j
			.update("INSERT INTO core.rls_probe (tenant_id, note) VALUES (?, 'x')", B.value())))
			.hasMessageContaining("row-level security");
	}

	@Test
	void cannotUpdateOrDeleteAnotherTenantsRows() {
		assertThat(tenants.<Integer>inTenant(A, j -> j.update("UPDATE core.rls_probe SET note = 'hacked' WHERE tenant_id = ?",
				B.value())))
			.isZero();
		assertThat(tenants.<Integer>inTenant(A, j -> j.update("DELETE FROM core.rls_probe WHERE tenant_id = ?", B.value())))
			.isZero();
		assertThat(tenants.<String>inTenant(B, j -> j.queryForObject("SELECT note FROM core.rls_probe", String.class)))
			.isEqualTo("row of " + B);
	}

	@Test
	void cannotMoveOwnRowToAnotherTenant() {
		assertThatThrownBy(() -> tenants.inTenant(A,
				j -> j.update("UPDATE core.rls_probe SET tenant_id = ?", B.value())))
			.hasMessageContaining("row-level security");
	}

	@Test
	void appRoleCannotDisableRowLevelSecurity() {
		assertThatThrownBy(() -> appJdbc.execute("ALTER TABLE core.rls_probe DISABLE ROW LEVEL SECURITY"))
			.hasMessageContaining("must be owner");
	}

	@Test
	void appRoleIsLeastPrivilege() {
		var row = new JdbcTemplate(owner).queryForMap(
				"SELECT rolsuper, rolbypassrls, rolcreatedb, rolcreaterole, rolcanlogin FROM pg_roles WHERE rolname = 'hcm_app'");
		assertThat(row).containsEntry("rolsuper", false)
			.containsEntry("rolbypassrls", false)
			.containsEntry("rolcreatedb", false)
			.containsEntry("rolcreaterole", false)
			.containsEntry("rolcanlogin", true);
		assertThat(new JdbcTemplate(owner).queryForObject("SELECT has_schema_privilege('hcm_app', 'core', 'CREATE')",
				Boolean.class))
			.isFalse();
	}

	@Test
	void serverStoresOnlyAPasswordHash() {
		String stored = new JdbcTemplate(owner)
			.queryForObject("SELECT rolpassword FROM pg_authid WHERE rolname = 'hcm_app'", String.class);
		assertThat(stored).startsWith("SCRAM-SHA-256$").doesNotContain("test-only-app-password");
	}

}
