package com.hcmintelligence.database;

import java.sql.Connection;
import java.sql.SQLException;
import java.sql.Statement;

import javax.sql.DataSource;

import org.postgresql.PGConnection;

/**
 * Gives the least-privilege application role {@code hcm_app} its login. The password is hashed on
 * the client (SCRAM-SHA-256) by PgJDBC, so the plain text never reaches the server or its logs.
 */
public final class AppRoleCredentials {

	public static final String APP_ROLE = "hcm_app";

	private AppRoleCredentials() {
	}

	public static void apply(DataSource ownerDataSource, char[] password) throws SQLException {
		if (password == null || password.length < 16) {
			throw new IllegalArgumentException("application role password must be at least 16 characters");
		}
		try (Connection connection = ownerDataSource.getConnection()) {
			connection.unwrap(PGConnection.class).alterUserPassword(APP_ROLE, password, "scram-sha-256");
			try (Statement statement = connection.createStatement()) {
				statement.execute("ALTER ROLE " + APP_ROLE + " LOGIN");
			}
		}
	}

}
