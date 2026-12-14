
import asyncio
import sys
from pathlib import Path

from mcp import Client, StdioServerParameters


server_params = StdioServerParameters(
    command=sys.executable,
    args=[str(Path(__file__).with_name("server.py"))]
)


async def main():

    async with Client(server_params) as client:

        print("Connected to MCP Server!")

        # 1. Add a new task
        print("\nAdding a task...")

        add_result = await client.call_tool(
            "add_task",
            {
                "title": "Learn MCP Client",
                "description": "Practice calling MCP tools using Python"
            }
        )

        for content in add_result.content:
            if hasattr(content, "text"):
                print(content.text)

        # 2. List all tasks
        print("\nFetching all tasks...")

        list_result = await client.call_tool("list_tasks", {})

        for content in list_result.content:
            if hasattr(content, "text"):
                print(content.text)


        # 3. Complete a task
        print("\nCompleting task ID 1...")

        complete_result = await client.call_tool(
            "complete_task",
            {
                "task_id": 1
            }
        )

        for content in complete_result.content:
            if hasattr(content, "text"):
                print(content.text)

        # 4. Verify the updated task list
        print("\nUpdated task list:")

        updated_result = await client.call_tool(
            "list_tasks",
            {}
        )

        for content in updated_result.content:
            if hasattr(content, "text"):
                print(content.text)

                # Read the tasks resource
        print("\nReading Tasks Resource...")

        resource_result = await client.read_resource(
            "tasks://all"
        )

        for content in resource_result.contents:
            if hasattr(content, "text"):
                print(content.text)

                # Retrieve the task summary prompt
        print("\nGetting Task Summary Prompt...")

        prompt_result = await client.get_prompt(
            "task_summary"
        )

        for message in prompt_result.messages:
            print(message.content.text)



if __name__ == "__main__":
    asyncio.run(main())
