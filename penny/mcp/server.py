"""
MCP (Model Control Protocol) server implementation for external service integration.
"""

import asyncio
import logging
from typing import Dict, Any, List
from fastapi import FastAPI, HTTPException, Depends
from pydantic import BaseModel
from penny.mcp.base import MCPToolDefinition, MCPToolResult

logger = logging.getLogger(__name__)

class MCPToolRequest(BaseModel):
    """Request to execute an MCP tool"""
    tool_name: str
    arguments: Dict[str, Any]

class MCPToolResponse(BaseModel):
    """Response from an MCP tool execution"""
    success: bool
    message: str
    data: Dict[str, Any] = {}

class MCPService:
    """Main MCP service that manages all external service clients"""
    
    def __init__(self, app: FastAPI):
        self.app = app
        self.clients: Dict[str, MCPToolDefinition] = {}
        self.setup_routes()
    
    def setup_routes(self):
        """Setup MCP API routes"""
        @self.app.get("/mcp/tools")
        async def list_tools():
            """List all available MCP tools"""
            all_tools = []
            for client_name, client in self.clients.items():
                try:
                    tools = await client.list_tools()
                    all_tools.extend(tools)
                except Exception as e:
                    logger.error(f"Error listing tools for {client_name}: {e}")
            return {"tools": all_tools}
        
        @self.app.post("/mcp/tool")
        async def execute_tool(request: MCPToolRequest):
            """Execute an MCP tool"""
            try:
                tool_name = request.tool_name
                arguments = request.arguments
                
                # Find the client that handles this tool
                client = self._find_client_for_tool(tool_name)
                if not client:
                    raise HTTPException(status_code=400, detail=f"No client found for tool: {tool_name}")
                
                # Execute the tool
                result = await client.execute_tool(tool_name, arguments)
                
                return {
                    "success": result.success,
                    "message": result.message,
                    "data": result.data
                }
                
            except Exception as e:
                logger.error(f"Error executing tool {request.tool_name}: {e}")
                raise HTTPException(status_code=500, detail=str(e))
    
    def _find_client_for_tool(self, tool_name: str) -> Any:
        """Find which client handles a specific tool"""
        # This is a simplified approach - in practice you'd want a more robust mapping
        for client_name, client in self.clients.items():
            try:
                tools = client.list_tools()
                for tool in tools:
                    if tool.name == tool_name:
                        return client
            except Exception:
                continue
        return None
    
    def add_client(self, name: str, client: MCPToolDefinition):
        """Add an MCP client to the service"""
        self.clients[name] = client
    
    def get_clients(self) -> Dict[str, MCPToolDefinition]:
        """Get all registered clients"""
        return self.clients.copy()