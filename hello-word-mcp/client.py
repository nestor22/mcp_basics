from mcp import ClientSession, StdioServerParameters, types
from mcp.client.stdio import stdio_client
import asyncio
import traceback

# client call the server
server_params=StdioServerParameters(
  command="uv",
  args=["run", "wheater.py"]
)

# run the connection 
async def run():
  try:
    print("startin stdio_client") 
    async with stdio_client(server_params) as (read, write):
      print("client connected, creating session...")
      async with ClientSession(read, write) as session:
        print("initializing session...")  
        await session.initialize()

        print("listing tools...")
        tools= await session.list_tools()
        print("available tools:", tools)

        print("calling the  tools...")
        result = await session.call_tool("get_weather", arguments={"location": "New York"})
        print("result:", result)




  except Exception as e:
    print("error:", e)
    traceback.print_exc()

if __name__ == '__main__':
  asyncio.run(run())
  