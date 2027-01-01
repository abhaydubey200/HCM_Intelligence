package com.hcmintelligence.observability;

import static org.assertj.core.api.Assertions.assertThat;

import org.junit.jupiter.api.Test;
import org.springframework.mock.web.MockFilterChain;
import org.springframework.mock.web.MockHttpServletRequest;
import org.springframework.mock.web.MockHttpServletResponse;

class RequestCorrelationFilterTests {

	private final RequestCorrelationFilter filter = new RequestCorrelationFilter();

	private MockHttpServletResponse run(String requestId) throws Exception {
		MockHttpServletRequest request = new MockHttpServletRequest("GET", "/livez");
		if (requestId != null) {
			request.addHeader(RequestCorrelationFilter.HEADER, requestId);
		}
		MockHttpServletResponse response = new MockHttpServletResponse();
		filter.doFilter(request, response, new MockFilterChain());
		return response;
	}

	@Test
	void generatesRequestIdAndSecurityHeaders() throws Exception {
		MockHttpServletResponse response = run(null);
		assertThat(response.getHeader(RequestCorrelationFilter.HEADER)).hasSize(32);
		RequestCorrelationFilter.SECURITY_HEADERS
			.forEach((name, value) -> assertThat(response.getHeader(name)).isEqualTo(value));
	}

	@Test
	void keepsSafeIncomingRequestId() throws Exception {
		assertThat(run("abc-123").getHeader(RequestCorrelationFilter.HEADER)).isEqualTo("abc-123");
	}

	@Test
	void replacesUnsafeOrOversizedRequestId() throws Exception {
		assertThat(run("x".repeat(500)).getHeader(RequestCorrelationFilter.HEADER)).hasSize(32);
		assertThat(run("bad\nvalue").getHeader(RequestCorrelationFilter.HEADER)).hasSize(32);
	}

}
