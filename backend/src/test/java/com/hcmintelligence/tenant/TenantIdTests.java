package com.hcmintelligence.tenant;

import static org.assertj.core.api.Assertions.assertThatNullPointerException;

import org.junit.jupiter.api.Test;

class TenantIdTests {

	@Test
	void rejectsNull() {
		assertThatNullPointerException().isThrownBy(() -> new TenantId(null));
	}

}
