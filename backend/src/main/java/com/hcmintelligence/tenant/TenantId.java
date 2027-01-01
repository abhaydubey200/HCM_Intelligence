package com.hcmintelligence.tenant;

import java.util.Objects;
import java.util.UUID;

/**
 * Identifier of a tenant (customer organisation). It must come from the verified, authenticated
 * identity and server-side membership, never from a value the browser sends.
 */
public record TenantId(UUID value) {

	public TenantId {
		Objects.requireNonNull(value, "tenant id");
	}

	@Override
	public String toString() {
		return value.toString();
	}

}
