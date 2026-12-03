"""
MCP configuration and initialization.
"""

import os
from typing import Optional

class MCPConfig:
    """Configuration for MCP integration"""
    
    def __init__(self):
        self.enabled: bool = os.getenv("MCP_ENABLED", "false").lower() == "true"
        self.port: int = int(os.getenv("MCP_PORT", "3000"))
        self.host: str = os.getenv("MCP_HOST", "localhost")
        self.api_key: Optional[str] = os.getenv("MCP_API_KEY")
        
    def is_enabled(self) -> bool:
        """Check if MCP is enabled"""
        return self.enabled

# Global configuration instance
mcp_config = MCPConfig()