import asyncio

from mcp import Client

from server import mcp


def call(tool, **args):
    async def run():
        async with Client(mcp) as client:
            return await client.call_tool(tool, args)
    return asyncio.run(run())


def test_unknown_category_is_zero():
    assert call("total", category="yachts").structured_content == {"result": 0}


def test_limit_is_respected():
    found = call("search", merchant="metro", limit=3).structured_content["result"]
    assert len(found) == 3


def test_bad_argument_is_refused():
    assert call("search", merchant="gym", limit="many").is_error
