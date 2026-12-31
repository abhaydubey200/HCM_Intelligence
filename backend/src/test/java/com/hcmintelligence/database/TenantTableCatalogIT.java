package com.hcmintelligence.database;

import static org.assertj.core.api.Assertions.assertThat;

import java.util.List;

import com.hcmintelligence.TestcontainersConfiguration;
import com.zaxxer.hikari.HikariDataSource;
import org.flywaydb.core.Flyway;
import org.junit.jupiter.api.Test;
import org.springframework.jdbc.core.JdbcTemplate;
import org.testcontainers.junit.jupiter.Container;
import org.testcontainers.junit.jupiter.Testcontainers;
import org.testcontainers.postgresql.PostgreSQLContainer;

/**
 * Fitness check over the real migrated schema: every table with a tenant_id column must have row
 * level security enabled and forced, a fail-closed tenant policy, and must not be owned by the
 * application role. Adding a tenant table without these fails the build.
 */
@Testcontainers
class TenantTableCatalogIT {

	@Container
	static final PostgreSQLContainer POSTGRES = new PostgreSQLContainer(TestcontainersConfiguration.POSTGRES);

	@Test
	void everyTenantTableHasForcedFailClosedRowLevelSecurity() {
		try (HikariDataSource ds = new HikariDataSource()) {
			ds.setJdbcUrl(POSTGRES.getJdbcUrl());
			ds.setUsername(POSTGRES.getUsername());
			ds.setPassword(POSTGRES.getPassword());
			ds.setMaximumPoolSize(4);
			Flyway.configure().dataSource(ds).load().migrate();
			List<String> violations = new JdbcTemplate(ds).queryForList("""
					SELECT n.nspname || '.' || c.relname
					FROM pg_class c
					JOIN pg_namespace n ON n.oid = c.relnamespace
					JOIN pg_attribute a ON a.attrelid = c.oid AND a.attname = 'tenant_id' AND NOT a.attisdropped
					WHERE c.relkind IN ('r', 'p')
					  AND n.nspname NOT IN ('pg_catalog', 'information_schema')
					  AND (NOT c.relrowsecurity
					       OR NOT c.relforcerowsecurity
					       OR pg_get_userbyid(c.relowner) = 'hcm_app'
					       OR NOT EXISTS (
					         SELECT 1 FROM pg_policies p
					         WHERE p.schemaname = n.nspname AND p.tablename = c.relname
					           AND p.qual LIKE '%NULLIF(current_setting(''app.tenant_id''%'))
					""", String.class);
			assertThat(violations).as("tenant tables without forced, fail-closed RLS").isEmpty();
		}
	}

}
