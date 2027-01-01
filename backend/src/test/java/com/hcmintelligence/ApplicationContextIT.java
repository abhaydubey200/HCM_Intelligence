package com.hcmintelligence;

import static org.assertj.core.api.Assertions.assertThat;

import java.net.URI;
import java.net.http.HttpClient;
import java.net.http.HttpRequest;
import java.net.http.HttpResponse;

import org.junit.jupiter.api.Test;
import org.springframework.boot.test.context.SpringBootTest;
import org.springframework.boot.test.web.server.LocalServerPort;
import org.springframework.context.annotation.Import;

@Import(TestcontainersConfiguration.class)
@SpringBootTest(webEnvironment = SpringBootTest.WebEnvironment.RANDOM_PORT)
class ApplicationContextIT {

	@LocalServerPort
	int port;

	private HttpResponse<String> get(String path) throws Exception {
		try (HttpClient client = HttpClient.newHttpClient()) {
			return client.send(HttpRequest.newBuilder(URI.create("http://localhost:" + port + path)).build(),
					HttpResponse.BodyHandlers.ofString());
		}
	}

	@Test
	void probesAreUpWithSecurityHeaders() throws Exception {
		HttpResponse<String> live = get("/livez");
		assertThat(live.statusCode()).isEqualTo(200);
		assertThat(live.body()).contains("UP");
		assertThat(live.headers().firstValue("X-Content-Type-Options")).hasValue("nosniff");
		assertThat(get("/readyz").body()).contains("UP");
	}

}
