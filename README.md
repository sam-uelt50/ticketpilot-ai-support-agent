
# TicketPilot - AI Customer Support Triage Agent

TicketPilot is a Python-based AI customer support agent powered by Google's Gemini API and function calling.

It classifies support tickets, gathers relevant context using tools, and drafts customer-facing replies.

## Features

- Processes 12 sample support tickets.
- Classifies tickets as billing, shipping, bug, or other.
- Supports multi-turn tool calling.
- Retrieves mock order and customer information.
- Checks refund eligibility using a mock policy.
- Limits execution to 5 tool-call rounds per ticket.
- Retries temporary Gemini API errors.
- Logs tool calls, arguments, and results.

## Available Tools

| Tool | Purpose |
|---|---|
| classify_ticket_category | Classifies support tickets. |
| lookup_order_status | Retrieves order information. |
| lookup_customer | Retrieves customer membership details. |
| check_refund_eligibility | Checks mock refund eligibility. |

## Technology Stack

- Python
- Google Gemini API
- Google Gen AI SDK
- python-dotenv

## Setup

Install dependencies:

```bash
pip install -r requirements.txt
```

Create a `.env` file in the project root:

```env
GEMINI_API_KEY=your_gemini_api_key
```

## Run the Agent

Process all tickets:

```bash
python main.py
```

Process a limited number:

```bash
python main.py --limit 3
```

Process one ticket:

```bash
python main.py --ticket-id T002
```

## Safety Test

Run:

```bash
python test_safety_cap.py
```

The test uses a fake Gemini client to verify that execution stops when the tool-call limit is reached.

## Project Scope

This is a learning project using mock order and customer databases. Refund eligibility means eligible for review, not that a refund has been approved or issued.

All customer replies are drafts. The application does not send messages, process payments, or issue refunds.
