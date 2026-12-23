
import os
from dotenv import load_dotenv
from google import genai
from google.genai import types

from tools import lookup_order_status, lookup_customer


# ==========================================
# 1. LOAD ENVIRONMENT VARIABLES
# ==========================================

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("GEMINI_API_KEY not found in .env file")


# ==========================================
# 2. INITIALIZE GEMINI
# ==========================================

client = genai.Client(api_key=api_key)

MODEL = "gemini-3.5-flash-lite"

MAX_TOOL_ROUNDS = 5


# ==========================================
# 3. DEFINE TOOL SCHEMAS
# ==========================================

order_tool = types.FunctionDeclaration(
    name="lookup_order_status",
    description=(
        "Look up an order by its ID. "
        "Use this whenever the user asks about an order's status."
    ),
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "order_id": types.Schema(
                type=types.Type.STRING,
                description="Order ID, for example A123."
            )
        },
        required=["order_id"]
    )
)


customer_tool = types.FunctionDeclaration(
    name="lookup_customer",
    description=(
        "Look up a customer using their email address. "
        "Use this when the user asks about customer details "
        "or membership information."
    ),
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "email": types.Schema(
                type=types.Type.STRING,
                description="Customer email address."
            )
        },
        required=["email"]
    )
)


# Register both tools
ticketpilot_tools = [
    types.Tool(
        function_declarations=[
            order_tool,
            customer_tool
        ]
    )
]


# ==========================================
# 4. TOOL EXECUTION DISPATCHER
# ==========================================


def execute_tool(function_call):
    """
    Safely execute Gemini-requested Python tools.
    """

    tool_name = function_call.name
    arguments = function_call.args or {}

    print("\n--- TOOL CALL ---")
    print(f"Function: {tool_name}")
    print(f"Arguments: {arguments}")

    try:

        if tool_name == "lookup_order_status":

            order_id = arguments.get("order_id")

            if not order_id:
                return {
                    "found": False,
                    "error": "MISSING_ARGUMENT",
                    "message": "The order_id argument is required."
                }

            result = lookup_order_status(order_id)

        elif tool_name == "lookup_customer":

            email = arguments.get("email")

            if not email:
                return {
                    "found": False,
                    "error": "MISSING_ARGUMENT",
                    "message": "The email argument is required."
                }

            result = lookup_customer(email)

        else:
            return {
                "found": False,
                "error": "UNKNOWN_TOOL",
                "message": f"Tool '{tool_name}' is not supported."
            }

        print("\n--- PYTHON TOOL RESULT ---")
        print(result)

        return result

    except Exception as error:

        print(f"Tool execution error: {error}")

        return {
            "found": False,
            "error": "TOOL_EXECUTION_ERROR",
            "message": "The requested operation could not be completed."
        }

# ==========================================
# 5. MAIN AI AGENT
# ==========================================


def ask_ticketpilot(question):
    system_instruction = """
    You are TicketPilot, an AI customer support assistant.

    Rules:
    1. Use lookup_order_status for order-related questions.
    2. Use lookup_customer for customer membership questions.
    3. If the user asks about an order and its customer's membership,
       first call lookup_order_status.
    4. Only use the email address returned by lookup_order_status
       when calling lookup_customer.
    5. Never use a customer's name as an email address.
    6. Never invent order or customer information.
    7. If a tool returns found=False, explain that the record
       could not be found.
    8. Give the user a clear, concise answer.
    """

    conversation_history.append(
    types.Content(
        role="user",
        parts=[types.Part.from_text(text=question)]
    )
)

    for round_number in range(MAX_TOOL_ROUNDS):

        response = client.models.generate_content(
            model=MODEL,
            contents=conversation,
            config=types.GenerateContentConfig(
                tools=ticketpilot_tools,
                system_instruction=system_instruction,
                temperature=0
            )
        )

        if not response.candidates:
            print("TicketPilot: No response received.")
            return None

        model_content = response.candidates[0].content

        # Preserve the complete Gemini response.
        conversation.append(model_content)

        function_calls = response.function_calls

        # No more tool calls: display final answer.
        if not function_calls:
            print("\n--- FINAL AI RESPONSE ---")
            print("TICKETPILOT:", response.text)
            return response.text

        print(f"\n--- TOOL ROUND {round_number + 1} ---")

        tool_responses = []

        for function_call in function_calls:

            print(f"Executing tool: {function_call.name}")
            print(f"Arguments: {function_call.args}")

            result = execute_tool(function_call)

            print(f"Tool result: {result}")

            tool_responses.append(
                types.Part.from_function_response(
                    name=function_call.name,
                    response=result,
                    id=function_call.id
                )
            )

        # Preserve tool results for the next Gemini request.
        conversation.append(
            types.Content(
                role="user",
                parts=tool_responses
            )
        )

    print("TicketPilot: Maximum tool execution rounds reached.")
    return None

    # 6. MULTI-ROUND TOOL EXECUTION LOOP
    # ======================================

    for round_number in range(MAX_TOOL_ROUNDS):

        function_calls = response.function_calls

        # No more tool calls: final response
        if not function_calls:
            print("\n--- FINAL AI RESPONSE ---")
            print("TICKETPILOT:", response.text)
            return response.text

        print(
            f"\n--- TOOL EXECUTION ROUND "
            f"{round_number + 1} ---"
        )

        tool_responses = []

        # Execute every function call in this response
        for function_call in function_calls:

            result = execute_tool(function_call)

            tool_response = types.Part.from_function_response(
                name=function_call.name,
                response=result,
                id=function_call.id
            )

            tool_responses.append(tool_response)

        # Preserve the model's previous response and send
        # all tool results back together.
        conversation = [
            types.Content(
                role="user",
                parts=[
                    types.Part.from_text(text=question)
                ]
            ),
            response.candidates[0].content,
            types.Content(
                role="user",
                parts=tool_responses
            )
        ]

        response = client.models.generate_content(
            model=MODEL,
            contents=conversation,
            config=types.GenerateContentConfig(
                tools=ticketpilot_tools,
                system_instruction=system_instruction,
                temperature=0
            )
        )

        print("\n--- GEMINI FOLLOW-UP RESPONSE ---")
        print(response)

    print("\nTICKETPILOT: Maximum tool execution rounds reached.")
    return None


# ==========================================
# 7. RUN APPLICATION
# ==========================================


if __name__ == "__main__":

    print("=" * 50)
    print("       TICKETPILOT AI SUPPORT AGENT")
    print("=" * 50)
    print("Type 'exit' or 'quit' to end the conversation.")

    while True:

        question = input("\nYou: ").strip()

        if question.lower() in ["exit", "quit", "bye"]:
            print("\nTicketPilot: Goodbye! Have a great day.")
            break

        if not question:
            print("TicketPilot: Please enter a question.")
            continue

        ask_ticketpilot(question)
