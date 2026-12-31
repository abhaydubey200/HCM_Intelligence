package com.hcmintelligence;

import org.junit.jupiter.api.Test;
import org.springframework.modulith.core.ApplicationModules;

/** Fails the build on module boundary violations and cycles between application modules. */
class ModularityTests {

	@Test
	void verifiesModuleStructure() {
		ApplicationModules.of(HcmPlatformApplication.class).verify();
	}

}
