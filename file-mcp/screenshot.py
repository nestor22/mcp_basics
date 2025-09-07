from mcp.server.fastmcp import FastMCP  
from mcp.server.fastmcp.utilities.types import Image

import pyautogui 
import io


# create the server
mcp = FastMCP("screenshotDemo")

@mcp.tool()
def capture_screenshot() -> Image:
  """
  Captures the current screen and return the image. use this tool wheterver the user requests a screenshot.
  """

  buffer = io.BytesIO()

  # the file canot exceeds the 1mb
  screenshot= pyautogui.screenshot()
  screenshot.convert("RGB").save(buffer, format="JPEG", quality=60, optimize=True)
  return Image(data=buffer.getvalue(), format="jpeg")

if __name__ == "__main__":
  mcp.run()

