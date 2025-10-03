import asyncio
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

async def test_complete_tool():
    """Test the complete all-in-one tool"""
    print("=== Testing Complete Paint Tool ===")
    
    server_params = StdioServerParameters(
        command="python",
        args=["example_mcp_server.py"]  # Your MCP server file
    )

    async with stdio_client(server_params) as (read, write):
        async with ClientSession(read, write) as session:
            await session.initialize()
            
            print("Drawing rectangle with text '15' in Paint...")
            result = await session.call_tool("draw_rectangle_with_text", arguments={"text": "15"})
            print(f"Result: {result.content[0].text}")
            
            print("\n=== Test Complete ===")
            print("Check your Paint window!")
            
            # Keep the script running so Paint stays open
            await asyncio.sleep(5)

if __name__ == "__main__":
    asyncio.run(test_complete_tool())