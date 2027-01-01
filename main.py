from fastmcp import FastMCP
import random
import json

mcp = FastMCP("simple calculator server")

@mcp.tool
def add(a:int,b:int) ->int:
    """add two num together.
    
    args:
        a: first num
        b: second num
        
    returns:
        the sum of a and b
                """

    return a + b

@mcp.tool
def random_num(min_val: int = 1, max_val : int = 100) -> int:
    """generate a random num whithin a range.
    
    Args:
        min_val : min value (default: 1)
        max_val : max value(default: 100)
    
    return :
        a random int between min_val and max_val
                """
    return random.randint(min_val, max_val)

@mcp.resource("info://server")
def server_info() -> str:
    """get info about this sever."""
    info = {
        "name":"simple calculator sever.",
        "version":"1.0.0",
        "description":"a basic mcp sever with math tools",
        "tools": ["add","random_num"],
        "author":"your name"
    }
    return json.dumps(info, indent=2)

if __name__ == "__main__":
    mcp.run(transport="http",host="0.0.0.0", port = 8000)


