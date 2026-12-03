import pytest
from unittest.mock import AsyncMock, MagicMock
from penny.mcp.base import MCPToolDefinition, MCPToolResult
from penny.mcp.zoho import ZohoMCPClient
from penny.mcp.invoice_ninja import InvoiceNinjaMCPClient

@pytest.mark.asyncio
async def test_zoho_mcp_client_list_tools():
    # Mock the Zoho clients
    mock_zoho = MagicMock()
    mock_calendar = MagicMock()
    mock_projects = MagicMock()
    
    client = ZohoMCPClient(mock_zoho, mock_calendar, mock_projects)
    tools = await client.list_tools()
    
    assert len(tools) == 8
    assert tools[0].name == "zoho_list_emails"
    assert isinstance(tools[0], MCPToolDefinition)

@pytest.mark.asyncio
async def test_zoho_mcp_client_execute_tool_success():
    # Mock the Zoho clients
    mock_zoho = AsyncMock()
    mock_calendar = AsyncMock()
    mock_projects = AsyncMock()
    
    mock_zoho.list_emails.return_value = [{"id": "1", "subject": "Test"}]
    
    client = ZohoMCPClient(mock_zoho, mock_calendar, mock_projects)
    result = await client.execute_tool("zoho_list_emails", {"folder": "Inbox"})
    
    assert result.success is True
    assert result.message == "Emails listed successfully"
    assert result.data["emails"] == [{"id": "1", "subject": "Test"}]
    mock_zoho.list_emails.assert_called_once_with(folder_name="Inbox")

@pytest.mark.asyncio
async def test_zoho_mcp_client_execute_tool_failure():
    # Mock the Zoho clients
    mock_zoho = AsyncMock()
    mock_calendar = AsyncMock()
    mock_projects = AsyncMock()
    
    mock_zoho.list_emails.side_effect = Exception("API Error")
    
    client = ZohoMCPClient(mock_zoho, mock_calendar, mock_projects)
    result = await client.execute_tool("zoho_list_emails", {"folder": "Inbox"})
    
    assert result.success is False
    assert "Error executing Zoho tool" in result.message

@pytest.mark.asyncio
async def test_invoice_ninja_mcp_client_list_tools():
    client = InvoiceNinjaMCPClient(api_key="test_key", base_url="https://api.invoice-ninja.com")
    tools = await client.list_tools()
    
    assert len(tools) == 3
    assert tools[0].name == "invoice_ninja_list_invoices"

@pytest.mark.asyncio
async def test_invoice_ninja_mcp_client_execute_tool_success(respx_mock):
    # Using respx to mock httpx calls
    import httpx
    
    api_url = "https://api.invoice-ninja.com/api/v1/invoices"
    respx_mock.get(api_url).mock(return_value=httpx.Response(200, json={"invoices": []}))
    
    client = InvoiceNinjaMCPClient(api_key="test_key", base_url="https://api.invoice-ninja.com")
    result = await client.execute_tool("invoice_ninja_list_invoices", {})
    
    assert result.success is True
    assert result.data["invoices"] == []

@pytest.mark.asyncio
async def test_invoice_ninja_mcp_client_execute_tool_failure(respx_mock):
    import httpx
    
    api_url = "https://api.invoice-ninja.com/api/v1/invoices"
    respx_mock.get(api_url).mock(return_value=httpx.Response(500))
    
    client = InvoiceNinjaMCPClient(api_key="test_key", base_url="https://api.invoice-ninja.com")
    result = await client.execute_tool("invoice_ninja_list_invoices", {})
    
    assert result.success is False
    assert "Error executing Invoice Ninja tool" in result.message
