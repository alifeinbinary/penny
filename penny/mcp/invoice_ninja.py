"""
Invoice Ninja MCP client for external service integration.
"""

from typing import Dict, Any, List
import httpx
from penny.mcp.base import MCPToolDefinition, MCPClient, MCPToolResult

class InvoiceNinjaMCPClient(MCPClient):
    """Invoice Ninja MCP client"""
    
    def __init__(self, api_key: str, base_url: str):
        super().__init__()
        self.api_key = api_key
        self.base_url = base_url.rstrip('/')
        self.headers = {
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json"
        }
    
    async def list_tools(self) -> List[MCPToolDefinition]:
        """List available Invoice Ninja tools"""
        return [
            MCPToolDefinition(
                name="invoice_ninja_list_invoices",
                description="List invoices from Invoice Ninja",
                parameters={}
            ),
            MCPToolDefinition(
                name="invoice_ninja_create_invoice",
                description="Create a new invoice in Invoice Ninja",
                parameters={
                    "client_id": {"type": "string", "description": "Client ID"},
                    "amount": {"type": "number", "description": "Invoice amount"},
                    "currency": {"type": "string", "description": "Currency code (optional)"},
                    "due_date": {"type": "string", "description": "Due date (YYYY-MM-DD) (optional)"}
                }
            ),
            MCPToolDefinition(
                name="invoice_ninja_list_clients",
                description="List clients from Invoice Ninja",
                parameters={}
            )
        ]
    
    async def execute_tool(self, tool_name: str, arguments: Dict[str, Any]) -> MCPToolResult:
        """Execute an Invoice Ninja tool"""
        try:
            if tool_name == "invoice_ninja_list_invoices":
                async with httpx.AsyncClient() as client:
                    response = await client.get(
                        f"{self.base_url}/api/v1/invoices",
                        headers=self.headers
                    )
                    response.raise_for_status()
                    result = response.json()
                    return MCPToolResult(success=True, message="Invoices listed successfully", data={"invoices": result})
            
            elif tool_name == "invoice_ninja_create_invoice":
                client_id = arguments.get("client_id")
                amount = arguments.get("amount")
                currency = arguments.get("currency", "USD")
                due_date = arguments.get("due_date")
                
                payload = {
                    "client_id": client_id,
                    "amount": amount,
                    "currency": currency
                }
                if due_date:
                    payload["due_date"] = due_date
                
                async with httpx.AsyncClient() as client:
                    response = await client.post(
                        f"{self.base_url}/api/v1/invoices",
                        headers=self.headers,
                        json=payload
                    )
                    response.raise_for_status()
                    result = response.json()
                    return MCPToolResult(success=True, message="Invoice created successfully", data={"invoice": result})
            
            elif tool_name == "invoice_ninja_list_clients":
                async with httpx.AsyncClient() as client:
                    response = await client.get(
                        f"{self.base_url}/api/v1/clients",
                        headers=self.headers
                    )
                    response.raise_for_status()
                    result = response.json()
                    return MCPToolResult(success=True, message="Clients listed successfully", data={"clients": result})
            
            else:
                return MCPToolResult(success=False, message=f"Unknown Invoice Ninja tool: {tool_name}")
                
        except Exception as e:
            return MCPToolResult(success=False, message=f"Error executing Invoice Ninja tool {tool_name}: {str(e)}")