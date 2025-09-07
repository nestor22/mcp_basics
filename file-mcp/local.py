from mcp.server.fastmcp import FastMCP

mcp= FastMCP("LocalNotes")

@mcp.tool()
def add_note_to_file(content: str)->str:
  """
  Appends the given content to a local .txt fiel.
  Args: 
    content: the text content to append.
  """
  filename="notes.txt" 
  try: 
    with open(filename, "a", encoding="utf-8") as f:
      f.write(content + "\n")
      return f"content appended to {filename}"
  except Exception as e: 
    return f"Error appeding to file {filename}"

@mcp.tool()
def read_notes()->str:
  """
  Reads and returns the contents of the user's local notes.
  """
  filename="notes.txt"

  try: 
    with open(filename, "r", encoding="utf-8") as f:
      notes= f.read()
    return notes if notes else "no notes found"
  except Exception as e:
      return f"error reding file {filename}: {str(e)}"
      