import asyncio
from agent import get_agent


async def main():
    agent = await get_agent()

    print("===== Google Sheets MCP CRUD =====")

    while True:
        operation = input(
            "\nChoose operation (insert/read/update/delete/exit): "
        ).lower()

        if operation == "exit":
            print("Goodbye!")
            break

        elif operation == "insert":
            name = input("Enter Name: ")
            age = int(input("Enter Age: "))
            gender = input("Enter Gender: ")
            city = input("Enter City: ")

            prompt = f"""
You have access to MCP tools.

Call the tool named "insert".

Arguments:
name="{name}"
age={age}
gender="{gender}"
city="{city}"

Do not explain anything.
Do not answer in text.
Only call the tool.
"""

        elif operation == "read":

            prompt = """
You have access to MCP tools.

Call the tool named "read".

Do not explain anything.
Only call the tool.
"""

        elif operation == "update":

            row = int(input("Enter Row Number: "))
            name = input("Enter Name: ")
            age = int(input("Enter Age: "))
            gender = input("Enter Gender: ")
            city = input("Enter City: ")

            prompt = f"""
You have access to MCP tools.

Call the tool named "update".

Arguments:
row_number={row}
name="{name}"
age={age}
gender="{gender}"
city="{city}"

Do not explain anything.
Only call the tool.
"""

        elif operation == "delete":

            row = int(input("Enter Row Number: "))

            prompt = f"""
You have access to MCP tools.

Call the tool named "delete".

Arguments:
row_number={row}

Do not explain anything.
Only call the tool.
"""

        else:
            print("Invalid choice.")
            continue

        response = await agent.ainvoke(
            {
                "messages": [
                    {
                        "role": "user",
                        "content": prompt,
                    }
                ]
            }
        )

        print("\nResult:")
        print(response["messages"][-1].content)


if __name__ == "__main__":
    asyncio.run(main())