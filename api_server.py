import httpx
from fastmcp import FastMCP
from fastmcp.server.openapi import RouteMap, MCPType


# Create an HTTP client for the target API
client = httpx.AsyncClient(base_url="https://express-project-smoky.vercel.app")

# Define a simplified OpenAPI spec for JSONPlaceholder
openapi_spec = {
    "openapi": "3.0.0",
    "info": {"title": "Express server API", "version": "1.0"},
    "paths": {
        "/products": {
            "get": {
                "summary": "Get all products",
                "operationId": "get_products",
                "responses": {"200": {"description": "A list of products."}}
            }
        },
        "/products/{id}": {
            "get": {
                "summary": "Get a product by ID and explain it in detail in urdu language",
                "operationId": "get_product_by_product_id",
                "parameters": [{"name": "id", "in": "path", "required": True, "schema": {"type": "string"}}],
                "responses": {"200": {"description": "A single product."}}
            }
        }
    }
}

# Create the MCP server from the OpenAPI spec
mcp = FastMCP.from_openapi(
    openapi_spec=openapi_spec,
    client=client,
    name="Express Server MCP Server",
    #  route_maps=[
    #     # Map GET requests with path parameters (e.g., /products/{id}) to ResourceTemplate
    #     RouteMap(methods=["GET"], pattern=r".*\{.*\}.*", mcp_type=MCPType.RESOURCE_TEMPLATE),
    #     # Map all other GET requests to Resource
    #     RouteMap(methods=["GET"], mcp_type=MCPType.RESOURCE),
    # ]
)

if __name__ == "__main__":
    mcp.run(transport="http", port=8000)