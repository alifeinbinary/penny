"""
Zoho MCP client for external service integration.
"""

from typing import Dict, Any, List
from penny.mcp.base import MCPToolDefinition, MCPClient, MCPToolResult
from penny.plugins.zoho.mail_client import ZohoClient
from penny.plugins.zoho.calendar_client import CalendarClient
from penny.plugins.zoho.projects_client import ProjectsClient

class ZohoMCPClient(MCPClient):
    """Zoho MCP client for email, calendar, and projects integration"""
    
    def __init__(self, zoho_client: ZohoClient, calendar_client: CalendarClient, projects_client: ProjectsClient):
        super().__init__()
        self.zoho_client = zoho_client
        self.calendar_client = calendar_client
        self.projects_client = projects_client
    
    async def list_tools(self) -> List[MCPToolDefinition]:
        """List available Zoho tools"""
        return [
            MCPToolDefinition(
                name="zoho_list_emails",
                description="List emails from Zoho Mail",
                parameters={
                    "folder": {"type": "string", "description": "Email folder to list (e.g., Inbox, Sent, Drafts)"}
                }
            ),
            MCPToolDefinition(
                name="zoho_read_email",
                description="Read a specific email from Zoho Mail",
                parameters={
                    "email_id": {"type": "string", "description": "Email ID to read"}
                }
            ),
            MCPToolDefinition(
                name="zoho_list_folders",
                description="List Zoho Mail folders",
                parameters={}
            ),
            MCPToolDefinition(
                name="zoho_list_calendar_events",
                description="List calendar events",
                parameters={
                    "start_date": {"type": "string", "description": "Start date (YYYY-MM-DD)"},
                    "end_date": {"type": "string", "description": "End date (YYYY-MM-DD)"}
                }
            ),
            MCPToolDefinition(
                name="zoho_create_calendar_event",
                description="Create a calendar event",
                parameters={
                    "title": {"type": "string", "description": "Event title"},
                    "start_time": {"type": "string", "description": "Start time (ISO format)"},
                    "end_time": {"type": "string", "description": "End time (ISO format)"},
                    "description": {"type": "string", "description": "Event description (optional)"}
                }
            ),
            MCPToolDefinition(
                name="zoho_list_projects",
                description="List projects",
                parameters={}
            ),
            MCPToolDefinition(
                name="zoho_list_project_tasks",
                description="List tasks in a project",
                parameters={
                    "project_id": {"type": "string", "description": "Project ID"}
                }
            ),
            MCPToolDefinition(
                name="zoho_create_project_task",
                description="Create a project task",
                parameters={
                    "project_id": {"type": "string", "description": "Project ID"},
                    "title": {"type": "string", "description": "Task title"},
                    "description": {"type": "string", "description": "Task description (optional)"},
                    "assignee": {"type": "string", "description": "Assignee email (optional)"}
                }
            )
        ]
    
    async def execute_tool(self, tool_name: str, arguments: Dict[str, Any]) -> MCPToolResult:
        """Execute a Zoho tool"""
        try:
            if tool_name == "zoho_list_emails":
                result = await self.zoho_client.list_emails(folder_name=arguments.get("folder"))
                return MCPToolResult(success=True, message="Emails listed successfully", data={"emails": result})
            
            elif tool_name == "zoho_read_email":
                result = await self.zoho_client.read_email(email_id=arguments.get("email_id"))
                return MCPToolResult(success=True, message="Email read successfully", data={"email": result})
            
            elif tool_name == "zoho_list_folders":
                result = await self.zoho_client.list_folders()
                return MCPToolResult(success=True, message="Folders listed successfully", data={"folders": result})
            
            elif tool_name == "zoho_list_calendar_events":
                start_date = arguments.get("start_date")
                end_date = arguments.get("end_date")
                result = await self.calendar_client.list_events(start_date, end_date)
                return MCPToolResult(success=True, message="Calendar events listed successfully", data={"events": result})
            
            elif tool_name == "zoho_create_calendar_event":
                title = arguments.get("title")
                start_time = arguments.get("start_time")
                end_time = arguments.get("end_time")
                description = arguments.get("description", "")
                result = await self.calendar_client.create_event(title, start_time, end_time, description)
                return MCPToolResult(success=True, message="Calendar event created successfully", data={"event": result})
            
            elif tool_name == "zoho_list_projects":
                result = await self.projects_client.list_projects()
                return MCPToolResult(success=True, message="Projects listed successfully", data={"projects": result})
            
            elif tool_name == "zoho_list_project_tasks":
                project_id = arguments.get("project_id")
                result = await self.projects_client.list_tasks(project_id)
                return MCPToolResult(success=True, message="Project tasks listed successfully", data={"tasks": result})
            
            elif tool_name == "zoho_create_project_task":
                project_id = arguments.get("project_id")
                title = arguments.get("title")
                description = arguments.get("description", "")
                assignee = arguments.get("assignee", "")
                result = await self.projects_client.create_task(project_id, title, description, assignee)
                return MCPToolResult(success=True, message="Project task created successfully", data={"task": result})
            
            else:
                return MCPToolResult(success=False, message=f"Unknown Zoho tool: {tool_name}")
                
        except Exception as e:
            return MCPToolResult(success=False, message=f"Error executing Zoho tool {tool_name}: {str(e)}")