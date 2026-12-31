package com.hcmintelligence.observability;

import java.io.IOException;
import java.util.Map;
import java.util.UUID;
import java.util.regex.Pattern;

import jakarta.servlet.FilterChain;
import jakarta.servlet.ServletException;
import jakarta.servlet.http.HttpServletRequest;
import jakarta.servlet.http.HttpServletResponse;

import org.slf4j.MDC;
import org.springframework.core.Ordered;
import org.springframework.core.annotation.Order;
import org.springframework.stereotype.Component;
import org.springframework.web.filter.OncePerRequestFilter;

/**
 * Adds a request ID (kept from the caller only if it is short and safe) to the log context and the
 * response, and sets security headers on every response. Logs never carry request bodies or
 * personal data.
 */
@Component
@Order(Ordered.HIGHEST_PRECEDENCE)
public class RequestCorrelationFilter extends OncePerRequestFilter {

	public static final String HEADER = "X-Request-ID";

	static final String MDC_KEY = "request_id";

	private static final Pattern SAFE_ID = Pattern.compile("[A-Za-z0-9._-]{1,64}");

	static final Map<String, String> SECURITY_HEADERS = Map.of(
			"Strict-Transport-Security", "max-age=63072000; includeSubDomains",
			"X-Content-Type-Options", "nosniff",
			"X-Frame-Options", "DENY",
			"Referrer-Policy", "no-referrer",
			"Cache-Control", "no-store",
			"Content-Security-Policy", "default-src 'none'; frame-ancestors 'none'");

	@Override
	protected void doFilterInternal(HttpServletRequest request, HttpServletResponse response, FilterChain chain)
			throws ServletException, IOException {
		String incoming = request.getHeader(HEADER);
		String requestId = (incoming != null && SAFE_ID.matcher(incoming).matches()) ? incoming
				: UUID.randomUUID().toString().replace("-", "");
		MDC.put(MDC_KEY, requestId);
		response.setHeader(HEADER, requestId);
		SECURITY_HEADERS.forEach(response::setHeader);
		try {
			chain.doFilter(request, response);
		}
		finally {
			MDC.remove(MDC_KEY);
		}
	}

}
