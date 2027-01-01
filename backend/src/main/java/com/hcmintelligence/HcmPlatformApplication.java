package com.hcmintelligence;

import org.springframework.boot.SpringApplication;
import org.springframework.boot.autoconfigure.SpringBootApplication;
import org.springframework.context.ConfigurableApplicationContext;

/**
 * HCM Intelligence core platform: a Spring Modulith modular monolith. Each direct sub-package is an
 * application module; boundaries are verified by {@code ModularityTests}.
 *
 * <p>Run with profile {@code migrate} to apply Flyway migrations as the schema owner and exit (one-off
 * ECS task before each deploy). The API itself connects as the least-privilege {@code hcm_app} role.
 */
@SpringBootApplication
public class HcmPlatformApplication {

	public static void main(String[] args) {
		ConfigurableApplicationContext context = SpringApplication.run(HcmPlatformApplication.class, args);
		if (context.getEnvironment().matchesProfiles("migrate")) {
			System.exit(SpringApplication.exit(context));
		}
	}

}
