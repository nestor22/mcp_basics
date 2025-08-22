from mcp.server.fastmcp import FastMCP

mcp = FastMCP('wheater')

@mcp.tool()
def get_weather(location: str) -> str:
  """ 
  gets the weater given a location
  Args:
    location: location, can be a city, country etc   
  """
  return f"the wheter is  hot and dry {location}"

if __name__== '__main__':
  mcp.run()
