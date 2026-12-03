"""
Base MCP client implementations for external services.
"""

from typing import Dict, Any, List
from pydantic import BaseModel

class MCPToolDefinition(BaseModel):
    """Definition of an MCP tool"""
    name: str
    description: str
    parameters: Dict[str, Any]

class MCPToolResult(BaseModel):
    """Result from an MCP tool execution"""
    success: bool
    message: str
    data: Dict[str, Any] = {}

class MCPClient:
    """Base MCP client class"""
    def __init__(self):
        pass
    
    async def list_tools(self) -> List[MCPToolDefinition]:
        """List available tools"""
        return []
    
    async def execute_tool(self, tool_name: str, arguments: Dict[str, Any]) -> MCPToolResult:
        """Execute a specific tool"""
        raise NotImplementedError("Subclasses must implement execute_tool")