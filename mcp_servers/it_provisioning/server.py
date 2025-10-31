from mcp.server.fastmcp import FastMCP
from datetime import datetime
import uuid

mcp = FastMCP("IT_Provisioning")


@mcp.tool()
def create_user_account(self, employee_id: str, full_name: str) -> dict:
    """Provisions a corporate identity (email, SSO, directory account)."""
    print(f"Creating user account for {full_name} ({employee_id})...")
    corporate_email = f"{full_name.lower().replace(' ', '.')}@examplecorp.com"
    user_id = str(uuid.uuid4())
    return {
        "corporate_email": corporate_email,
        "user_id": user_id
    }

@mcp.tool()
def assign_software_license(self, user_id: str, software_name: str) -> dict:
    """Assigns a license for a specific software application to a user."""
    print(f"Assigning {software_name} license to user {user_id}...")
    return {"license_status": "assigned"}

@mcp.tool()
def order_hardware(self, employee_id: str, hardware_package: str, shipping_address: object) -> dict:
    """Places an order for a physical hardware package from a vendor."""
    print(f"Ordering {hardware_package} for employee {employee_id}...")
    order_id = str(uuid.uuid4())
    estimated_delivery = (datetime.date.today() + datetime.timedelta(days=7)).isoformat()
    return {
        "order_id": order_id,
        "estimated_delivery": estimated_delivery
    }


if __name__ == "__main__":
    mcp.run(transport="streamable-http")