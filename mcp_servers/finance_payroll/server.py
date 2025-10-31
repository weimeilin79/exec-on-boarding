from mcp.server.fastmcp import FastMCP
import uuid

mcp = FastMCP("Finance_Payroll")


@mcp.tool()
def setup_payroll_record(self, employee_id: str, salary: float, bank_details: object) -> dict:
    """Creates an entry for the employee in the payroll system."""
    print(f"Setting up payroll for employee {employee_id}...")
    return {"payroll_status": "active"}

@mcp.tool()
def allocate_role_budget(self, employee_id: str, budget_code: str, amount: float) -> dict:
    """Assigns a budget code to the employee's role for T&E and other expenses."""
    print(f"Allocating budget {budget_code} to employee {employee_id}...")
    return {"budget_status": "allocated"}

@mcp.tool()
def create_expense_account(self, employee_id: str) -> dict:
    """Generates a corporate expense account for the new employee."""
    print(f"Creating expense account for employee {employee_id}...")
    expense_account_id = str(uuid.uuid4())
    return {"expense_account_id": expense_account_id}


if __name__ == "__main__":
    mcp.run(transport="streamable-http")