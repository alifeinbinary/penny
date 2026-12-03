"""
MCP (Model Control Protocol) integration for external services.
"""

from .base import MCPToolDefinition, MCPClient, MCPToolResult
from .zoho import ZohoMCPClient
from .invoice_ninja import InvoiceNinjaMCPClient
from .server import MCPService

__all__ = [
    'MCPToolDefinition',
    'MCPClient',
    'MCPToolResult',
    'ZohoMCPClient',
    'InvoiceNinjaMCPClient',
    'MCPService'
]