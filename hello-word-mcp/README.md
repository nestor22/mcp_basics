

`mcp install weater`
instala automaticamente el mcp detro de claude 

varia un poco a la configuracion manual 
```
{
  "mcpServers": {
    "airbnb": {
      "command": "npx",
      "args": [
        "-y",
        "@openbnb/mcp-server-airbnb",
        "--ignore-robots-txt"
      ]
    },
    "wheather":{
      "command": "uv",
      "args": [
        "--directory",
        "D:\\python\\mcp_basics\\hello-word-mcp",
        "run",
        "wheater.py"
      ]
    }
  }

}
```