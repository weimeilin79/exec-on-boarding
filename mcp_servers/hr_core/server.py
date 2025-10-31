from mcp.server.fastmcp import FastMCP
from datetime import date
import uuid

mcp = FastMCP("HR_Core")


@mcp.tool()
def create_employee_record(self, full_name: str, personal_email: str, start_date: date, job_title: str, location: str) -> dict:
    """Creates a new, unique record for an employee in the HRIS system."""
    print(f"Creating employee record for {full_name}...")
    employee_id = str(uuid.uuid4())
    return {
        "employee_id": employee_id,
        "status": "pending_activation"
    }

@mcp.tool()
def get_employee_record(self, employee_id: str) -> dict:
    """Retrieves the current state of an employee's record."""
    print(f"Getting employee record for {employee_id}...")
    return {
        "employee_id": employee_id,
        "full_name": "John Doe",
        "personal_email": "john.doe@example.com",
        "start_date": "2025-10-29",
        "job_title": "Software Engineer",
        "location": "New York",
        "status": "active"
    }

@mcp.tool()
def update_employee_status(self, employee_id: str, new_status: str) -> dict:
    """Updates an employee's status (e.g., from pending to active, or to terminated)."""
    print(f"Updating status for employee {employee_id} to {new_status}...")
    return {"status": "success"}

if __name__ == "__main__":
    mcp.run(transport="streamable-http")