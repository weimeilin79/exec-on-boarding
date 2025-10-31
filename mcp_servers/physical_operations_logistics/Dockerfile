# Stage 1: Build the application
FROM maven:3.8.5-openjdk-17 AS build
WORKDIR /app
COPY pom.xml .
RUN mvn dependency:go-offline
COPY src ./src
RUN mvn package -DskipTests

# Stage 2: Run the application
FROM openjdk:17.0.1-jdk-slim
WORKDIR /app
COPY --from=build /app/target/mcp-0.0.1-SNAPSHOT.jar .
EXPOSE 8080
CMD ["java", "-jar", "mcp-0.0.1-SNAPSHOT.jar"]
