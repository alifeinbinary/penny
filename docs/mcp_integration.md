# Penny MCP Integration Documentation

## Overview

The Model Context Protocol (MCP) integration in Penny allows the agent to interact with external services via standardized tool definitions. This enables Penny to perform actions in third-party applications like Zoho and Invoice Ninja, effectively extending its capabilities beyond its internal logic.

## Architecture

The MCP implementation follows a provider-based pattern:

1.  **`MCPClient` (Base Class):** Defines the interface for all MCP clients. It requires implementations of `list_tools()` and `execute_tool()`.
2.  **`MCPToolDefinition`:** A Pydantic model that defines the name, description, and parameters of a tool.
3.  **`MCPToolResult`:** A Pydantic model that encapsulates the success status, a message, and the returned data from a tool execution.
4.  **Service-Specific Clients:**
    *   **`ZohoMCPClient`:** Integrates with Zoho Mail, Calendar, and Projects by wrapping existing Zoho plugins.
    *   **`InvoiceNinjaMCPClient`:** Integrates with Invoice Ninja via its REST API using `httpx`.

## Supported Services

### 1. Zoho Integration

The Zoho MCP client provides tools to interact with the following services:

#### Zoho Mail
- `zoho_list_emails`: List emails from a specified folder.
- `zoho_read_email`: Read the content of a specific email.
- `zoho_list_folders`: List all available mail folders.

#### Zoho Calendar
- `zoho_list_calendar_events`: List events within a date range.
- `zoho_create_calendar_event`: Create a new calendar event.

#### Zoho Projects
- `zoho_list_projects`: List all active projects.
- `zoho_list_project_tasks`: List tasks within a specific project.
- `zoho_create_project_task`: Create a new task in a project.

### 2. Invoice Ninja Integration

The Invoice Ninja MCP client provides tools for financial management:

#### Invoices
- `invoice_ninja_list_invoices`: Retrieve a list of all invoices.
- `invoice_ninja_create_invoice`: Create a new invoice for a client.

#### Clients
- `invoice_ninja_list_clients`: Retrieve a list of all clients.

## Configuration

To use these integrations, the following environment variables or configuration settings must be provided:

- **Zoho:** Requires valid credentials/tokens for the Zoho plugins.
- **Invoice Ninja:**
    - `INVOICE_NINJA_API_KEY`: Your API key.
    - `INVOICE_NINJA_BASE_URL`: The base URL of your Invoice Ninja instance (e.g., `https://app.invoiceninja.com`).

## Usage in Penny

The MCP server is automatically initialized during the Penny startup lifecycle. External agents can connect to the MCP server to discover and call these tools.

---
*Documentation generated for Penny MCP Integration.*
