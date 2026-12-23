
import os
from dotenv import load_dotenv
from google import genai
from google.genai import types

from tools import lookup_order_status


# 1. Load API key securely
load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("GEMINI_API_KEY not found in .env file")


# 2. Initialize Gemini
client = genai.Client(api_key=api_key)
  
MODEL = "gemini-3.5-flash-lite"


# 3. Define the tool schema
order_tool = types.FunctionDeclaration(
    name="lookup_order_status",
    description="Look up the current shipping status of an order by its ID. Use this tool whenever the user asks about an order.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "order_id": types.Schema(
                type=types.Type.STRING,
                description="The unique order ID, for example A123"
            )
        },
        required=["order_id"]
    )
)


# 4. Ask Gemini a question
def ask_ticketpilot(question: str):

    print("\nUSER:", question)

    response = client.models.generate_content(
        model=MODEL,
        contents=question,
        config=types.GenerateContentConfig(
            tools=[
                types.Tool(
                    function_declarations=[order_tool]
                )
            ],
            system_instruction=(
                "You are TicketPilot, a helpful customer support assistant. "
                "Use the order lookup tool for order status questions. "
                "Never invent order information. "
                "If an order is not found, clearly tell the user."
            )
        )
    )

    # 5. Inspect the raw model response
    print("\n--- RAW GEMINI RESPONSE ---")
    print(response)

    # 6. Find the requested function call
    function_calls = response.function_calls

    if not function_calls:
        print("\nTICKETPILOT:", response.text)
        return

    # 7. Execute the Python function
    for function_call in function_calls:

        if function_call.name == "lookup_order_status":

            arguments = function_call.args

            print("\n--- TOOL CALL ---")
            print("Function:", function_call.name)
            print("Arguments:", arguments)

            result = lookup_order_status(
                arguments["order_id"]
            )

            print("\n--- PYTHON TOOL RESULT ---")
            print(result)

            # 8. Send the tool result back to Gemini
            tool_response = types.Part.from_function_response(
                name=function_call.name,
                response=result
            )

            final_response = client.models.generate_content(
                model=MODEL,
                contents=[
                    types.Content(
                        role="user",
                        parts=[types.Part.from_text(text=question)]
                    ),
                    response.candidates[0].content,
                    types.Content(
                        role="user",
                        parts=[tool_response]
                    )
                ],
                config=types.GenerateContentConfig(
                    system_instruction=(
                        "You are TicketPilot. Answer using the "
                        "provided tool result. Never invent order details."
                    )
                )
            )

            # 9. Display final answer
            print("\n--- FINAL AI RESPONSE ---")
            print("TICKETPILOT:", final_response.text)


# 10. Run the application
if __name__ == "__main__":

    print("=" * 45)
    print("       TICKETPILOT AI SUPPORT AGENT")
    print("=" * 45)

    question = input("\nAsk about an order: ")

    ask_ticketpilot(question)
