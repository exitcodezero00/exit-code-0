import asyncio

from mcp import Client

from server import mcp


async def main():
    async with Client(mcp) as client:
        found = await client.call_tool("search", {"merchant": "cloud", "limit": 2})
        for expense in found.structured_content["result"]:
            print(expense)
        bad = await client.call_tool("search", {"merchant": "gym", "limit": "many"})
        print(bad.is_error, bad.content[0].text)
        page = await client.read_resource("expenses://merchants")
        print(page.contents[0].text)
        prompt = await client.get_prompt("audit", {"category": "sport"})
        print(prompt.messages[0].content.text)


asyncio.run(main())
