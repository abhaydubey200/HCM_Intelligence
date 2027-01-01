package com.hcmintelligence.database;

import javax.sql.DataSource;

import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.beans.factory.annotation.Value;
import org.springframework.boot.ApplicationArguments;
import org.springframework.boot.ApplicationRunner;
import org.springframework.context.annotation.Profile;
import org.springframework.stereotype.Component;

/**
 * Runs in the one-off migrate task after Flyway has applied migrations (Flyway runs while the
 * context starts, before runners). Sets the application role login from the dedicated secret.
 */
@Component
@Profile("migrate")
class MigrateModeRunner implements ApplicationRunner {

	private static final Logger log = LoggerFactory.getLogger(MigrateModeRunner.class);

	private final DataSource dataSource;

	private final String appPassword;

	private final String environment;

	MigrateModeRunner(DataSource dataSource, @Value("${hcm.database.app-password:}") String appPassword,
			@Value("${hcm.environment}") String environment) {
		this.dataSource = dataSource;
		this.appPassword = appPassword;
		this.environment = environment;
	}

	@Override
	public void run(ApplicationArguments args) throws Exception {
		if (appPassword.isBlank()) {
			if (!"local".equals(environment)) {
				throw new IllegalStateException("HCM_APP_DB_PASSWORD is required outside local");
			}
			log.warn("No application role password set; hcm_app stays NOLOGIN (local only)");
			return;
		}
		AppRoleCredentials.apply(dataSource, appPassword.toCharArray());
		log.info("Application role login updated");
	}

}
