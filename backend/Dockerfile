# syntax=docker/dockerfile:1
FROM eclipse-temurin:25-jdk-noble AS build
WORKDIR /src
COPY .mvn .mvn
COPY mvnw pom.xml ./
RUN --mount=type=cache,target=/root/.m2 ./mvnw -B -q dependency:go-offline
COPY src ./src
RUN --mount=type=cache,target=/root/.m2 ./mvnw -B -q -DskipTests package \
 && java -Djarmode=tools -jar target/hcm-platform-*.jar extract --layers --launcher --destination /extract

FROM eclipse-temurin:25-jre-noble AS runtime
# Apply OS security updates published after the base image was built (grype gate fails on fixable High).
RUN apt-get update \
 && DEBIAN_FRONTEND=noninteractive apt-get -y upgrade --no-install-recommends \
 && rm -rf /var/lib/apt/lists/* \
 && groupadd --system app && useradd --system --gid app --home /app app
WORKDIR /app
COPY --from=build --chown=app:app /extract/dependencies/ ./
COPY --from=build --chown=app:app /extract/spring-boot-loader/ ./
COPY --from=build --chown=app:app /extract/snapshot-dependencies/ ./
COPY --from=build --chown=app:app /extract/application/ ./
ARG GIT_SHA=unknown
ENV HCM_GIT_SHA=$GIT_SHA \
    JAVA_TOOL_OPTIONS="-XX:MaxRAMPercentage=75 -XX:+ExitOnOutOfMemoryError"
USER app
EXPOSE 8000
ENTRYPOINT ["java", "org.springframework.boot.loader.launch.JarLauncher"]
