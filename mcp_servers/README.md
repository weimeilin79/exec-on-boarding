# MCP Servers

This document outlines how to start each of the MCP servers individually.

## Finance, HR, and IT Servers (Python)

These servers are Python-based and use a similar startup process.

- `finance_payroll`
- `hr_core`
- `it_provisioning`

### Starting the Server

To start any of these Python servers, follow these steps from within the server's directory (e.g., `finance_payroll`):

1. **Create and activate a virtual environment:**
   ```bash
   python3 -m venv env
   source env/bin/activate
   ```

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the server:**
   ```bash
   python server.py
   ```

## Legal & Compliance Server (TypeScript)

This server is a TypeScript application.

### Starting the Server

Navigate to the `legal_compliance` directory and follow these steps:

1. **Install dependencies:**
   ```bash
   npm install
   ```

2. **Build the project:**
   ```bash
   npm run build
   ```

3. **Start the server:**
   ```bash
   npm start
   ```

## Physical Operations & Logistics Server (Java)

This server is a Java-based Spring Boot application.

### Starting the Server

Navigate to the `physical_operations_logistics` directory and use Maven to run the application:

```bash
./mvnw spring-boot:run
```

Alternatively, you can build the project and run the JAR file:

1. **Package the application:**
   ```bash
   ./mvnw package
   ```

2. **Run the JAR file:**
   ```bash
   java -jar target/mcp-0.0.1-SNAPSHOT.jar
   ```
