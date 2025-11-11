import random
from fastmcp import FastMCP
import json

# Create a FastMCP server instance
mcp = FastMCP(name="Demo Server")

@mcp.tool
def roll_dice(n_dice: int = 1) -> list[int]:
    """Roll n_dice 6-sided dice and return the results."""
    return [random.randint(1,6)for _ in range(n_dice)]

@mcp.tool
def add_numbers(a: float, b:float) -> float:
    """Add two numbers together."""
    return a+b

@mcp.tool
def random_number(min_val: int =1, max_val: int =100) -> int:
    """Generate random number within a rang

    Args:
        min_val : Mininmun value (default: 1)
        max_val : Maximum value (default: 100)

    Returns:
        A random number between min_val and max_val
        """
    return random.randint(min_val, max_val)  

# Resources: server information
@mcp.resource("info://server")
def server_info() -> str:
    """Get information about this Server."""
    info = {
        "name": "Simple Calculator Server",
        "version":"1.0.0",
        "description": "A basic MCP server with math tools",
        "tools": ["add_numbers", "roll_dice", "random_number"],
        "author": "Kanishka Sah"
    }
    return json.dumps(info, indent=2)

# start the server
if __name__ == "__main__":
    # mcp.run()   ## for local server
    mcp.run(transport="http", host="0.0.0.0", port=8000)  #remote derver

# def main():
#     print("Hello from expense-tracker-mcp-server!")


# if __name__ == "__main__":
#     main()

