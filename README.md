# TicketPilot — AI Customer Support Agent

TicketPilot is a Python-based AI customer support agent powered by Google's Gemini API and function calling.

It enables users to retrieve order information and customer membership details through natural-language questions.

### Core Features
- Order status lookup using order IDs.
- Customer membership lookup using email addresses.
- Gemini-powered function calling and tool selection.
- Python execution of AI-requested tools.
- Tool results returned to Gemini for response generation.
- Sequential multi-tool execution for questions requiring multiple data sources.
- Input validation and structured error handling.
- Interactive command-line conversation loop.

### Optional Stretch Goal
Implemented a second independent customer lookup tool and integrated it with the original order lookup tool. TicketPilot can retrieve an order's customer email, use it to look up membership information, and combine both results into a single response.

### Technology Stack
- Python
- Google Gemini API
- Google Gen AI SDK
- python-dotenv

### Example
**User:** What's the status of order A123, and what membership does its customer have?

**TicketPilot:** Order A123 has been shipped and is estimated for delivery on December 26, 2026. The customer has a Premium membership.

### Project Scope
This is a learning project using mock order and customer databases. It demonstrates AI function calling, tool execution, multi-tool orchestration, input validation, and structured error handling.