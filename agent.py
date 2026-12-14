
import asyncio
import sys
import json
from pathlib import Path

from mcp import Client, StdioServerParameters
from ai_client import ask_ai


server_params = StdioServerParameters(
    command=sys.executable,
    args=[str(Path(__file__).with_name("server.py"))]
)



async def main():

    async with Client(server_params) as mcp_client:

        print("Connected to MCP Server!")

        result = await mcp_client.list_tools()

        groq_tools = []

        for tool in result.tools:
            groq_tools.append({
                "type": "function",
                "function": {
                    "name": tool.name,
                    "description": tool.description or tool.name,
                    "parameters": tool.input_schema
                }
            })

        print("Available tools:", [t.name for t in result.tools])
        print("\nTask Manager AI is ready!")
        print("Type 'exit' to quit.\n")

        # Maintain conversation history
        messages = [
            {
                "role": "system",
                "content": "You are a helpful task management assistant. Use available tools when needed."
            }
        ]

        # Continuous conversation loop
        while True:

            user_input = input("\nYou: ").strip()

            if user_input.lower() in ["exit", "quit"]:
                print("Goodbye!")
                break

            if not user_input:
                continue

            messages.append({
                "role": "user",
                "content": user_input
            })

            response = ask_ai(messages, groq_tools)

            while response.tool_calls:

                messages.append(response)

                for tool_call in response.tool_calls:

                    tool_name = tool_call.function.name

                    arguments = json.loads(
                        tool_call.function.arguments
                    )

                    print(f"\nAI selected tool: {tool_name}")

                    tool_result = await mcp_client.call_tool(
                        tool_name,
                        arguments
                    )

                    result_text = "\n".join(
                        block.text
                        for block in tool_result.content
                        if hasattr(block, "text")
                    )

                    messages.append({
                        "role": "tool",
                        "tool_call_id": tool_call.id,
                        "content": result_text
                    })

                response = ask_ai(messages, groq_tools)

            messages.append({
                "role": "assistant",
                "content": response.content or ""
            })

            print("\nAssistant:", response.content)
            

if __name__ == "__main__":
    asyncio.run(main())


