package com.hcmintelligence;

import static com.tngtech.archunit.lang.syntax.ArchRuleDefinition.noClasses;

import com.tngtech.archunit.core.domain.JavaClasses;
import com.tngtech.archunit.core.importer.ClassFileImporter;
import com.tngtech.archunit.core.importer.ImportOption;
import org.junit.jupiter.api.Test;

/** Architecture fitness rules from the constitution that are cheap to enforce in code. */
class ArchitectureRulesTests {

	private final JavaClasses classes = new ClassFileImporter()
		.withImportOption(ImportOption.Predefined.DO_NOT_INCLUDE_TESTS)
		.importPackages("com.hcmintelligence");

	@Test
	void noFloatingPointInProductionCode() {
		noClasses().should()
			.dependOnClassesThat()
			.haveFullyQualifiedName("java.lang.Float")
			.orShould()
			.dependOnClassesThat()
			.haveFullyQualifiedName("java.lang.Double")
			.because("money and payroll use BigDecimal; floating point is forbidden (constitution rule 6)")
			.check(classes);
	}

	@Test
	void onlyTenancyModuleSetsTenantContext() {
		noClasses().that()
			.resideOutsideOfPackage("com.hcmintelligence.tenant..")
			.should()
			.dependOnClassesThat()
			.haveSimpleName("TransactionTemplate")
			.because("tenant-owned data is reached only through TenantTransactions")
			.check(classes);
	}

}
