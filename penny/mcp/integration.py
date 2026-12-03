"""
MCP (Model Control Protocol) integration for Penny.
This module provides MCP server functionality for external service integration.
"""

import logging
from typing import Optional, Dict, Any
from fastapi import FastAPI
from penny.mcp.server import MCPService
from penny.mcp.config import mcp_config

logger = logging.getLogger(__name__)

class MCPIntegration:
    """Main MCP integration class"""
    
    def __init__(self, app: FastAPI):
        self.app = app
        self.mcp_service: Optional[MCPService] = None
        self.is_initialized = False
        
    def initialize(self, zoho_client=None, invoice_ninja_client=None, 
                calendar_client=None, projects_client=None):
        """Initialize MCP service with external clients"""
        if not mcp_config.is_enabled():
            logger.info("MCP is disabled by configuration")
            return False
            
        try:
            # Create MCP service
            self.mcp_service = MCPService(self.app)
            
            # Add external service clients if available
            if zoho_client:
                from penny.mcp.zoho import ZohoMCPClient
                zoho_mcp = ZohoMCPClient(zoho_client, calendar_client, projects_client)
                self.mcp_service.add_client("zoho", zoho_mcp)
                logger.info("Zoho MCP client registered")
            
            if invoice_ninja_client:
                from penny.mcp.invoice_ninja import InvoiceNinjaMCPClient
                invoice_ninja_mcp = InvoiceNinjaMCPClient(
                    invoice_ninja_client.api_key, 
                    invoice_ninja_client.base_url
                )
                self.mcp_service.add_client("invoice_ninja", invoice_ninja_mcp)
                logger.info("Invoice Ninja MCP client registered")
                
            self.is_initialized = True
            logger.info("MCP integration initialized successfully")
            return True
            
        except Exception as e:
            logger.error(f"Failed to initialize MCP integration: {e}")
            return False
    
    def is_enabled(self) -> bool:
        """Check if MCP is enabled"""
        return mcp_config.is_enabled() and self.is_initialized
    
    def get_service(self) -> Optional[MCPService]:
        """Get the MCP service instance"""
        return self.mcp_service

# Global instance
mcp_integration = MCPIntegration(None)