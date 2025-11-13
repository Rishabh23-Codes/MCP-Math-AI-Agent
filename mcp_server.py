# from mcp.server.fastmcp import FastMCP

# #  initializing or loading the Math-specific model or configuration for use in later computations.
# mcp=FastMCP("Math")

# # Calls the 'tool' method on the 'mcp' instance, activating or accessing the specific 
# # functionality or utility provided by the FastMCP class for the Math subject.
# @mcp.tool()
# def add(a:int,b:int) -> int:
#     """Add the two numbers"""
#     return a+b

# @mcp.tool()
# def multiply(a:int,b:int) -> int:
#     """Multiply the two numbers"""
#     return a*b

# if __name__=='__main__':
#     # Executes the 'run' method of the 'mcp' instance, starting the program or process 
#     # using standard input/output (stdio) for communication, allowing interaction via the console or terminal.
#     mcp.run(transport='stdio')


from mcp.server.fastmcp import FastMCP

mcp = FastMCP("Math")

@mcp.tool()
def mathematical_expression_solver(a:str)->int:
    """solve the mathematical equation"""
    return int(eval(a))

if __name__ == '__main__':
    mcp.run(transport='stdio')