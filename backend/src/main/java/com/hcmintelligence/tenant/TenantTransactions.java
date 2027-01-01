package com.hcmintelligence.tenant;

import java.util.Objects;
import java.util.function.Function;

import org.springframework.jdbc.core.JdbcTemplate;
import org.springframework.stereotype.Component;
import org.springframework.transaction.support.TransactionTemplate;

/**
 * The only supported way to touch tenant-owned tables. Runs the work in one transaction with the
 * PostgreSQL setting {@code app.tenant_id} applied transaction-locally (equivalent to
 * {@code SET LOCAL}), so the value is discarded at commit or rollback and cannot leak to the next
 * user of a pooled connection. Row-level security policies read it with
 * {@code NULLIF(current_setting('app.tenant_id', true), '')::uuid}, so a connection without a
 * tenant sees no rows (fail closed).
 */
@Component
public class TenantTransactions {

	private final JdbcTemplate jdbc;

	private final TransactionTemplate transactions;

	public TenantTransactions(JdbcTemplate jdbc, TransactionTemplate transactions) {
		this.jdbc = jdbc;
		this.transactions = transactions;
	}

	public <T> T inTenant(TenantId tenant, Function<JdbcTemplate, T> work) {
		Objects.requireNonNull(tenant, "tenant");
		return transactions.execute(status -> {
			jdbc.queryForObject("select set_config('app.tenant_id', ?, true)", String.class, tenant.toString());
			return work.apply(jdbc);
		});
	}

}
