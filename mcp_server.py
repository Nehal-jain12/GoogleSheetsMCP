from mcp.server.fastmcp import FastMCP
from google_tools import (
    insert_row,
    read_rows,
    update_row,
    delete_row,
)

mcp = FastMCP("Google Sheets MCP")


@mcp.tool()
def insert(name: str, age: int, gender: str, city: str):
    """Insert a student record into Google Sheets."""
    return insert_row(name, age, gender, city)


@mcp.tool()
def read():
    """Read all student records."""
    return read_rows()


@mcp.tool()
def update(row_number: int, name: str, age: int, gender: str, city: str):
    """Update a student record."""
    return update_row(row_number, name, age, gender, city)


@mcp.tool()
def delete(row_number: int):
    """Delete a student record."""
    return delete_row(row_number)


if __name__ == "__main__":
    mcp.run()