import asyncio
import json

from mcp import Client

from server1 import mcp


async def main():
    async with Client(mcp) as client:
        for tool in (await client.list_tools()).tools:
            print(tool.name, "-", tool.description)
            print(json.dumps(tool.input_schema, indent=2))
        result = await client.call_tool("total", {"category": "groceries"})
        print(result.structured_content)


asyncio.run(main())
