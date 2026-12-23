
# TicketPilot AI Support Agent

An AI-powered order support agent built with Python and Google's Gemini API. TicketPilot uses function calling to retrieve order information through a Python function and generate responses grounded in the returned data.

## Overview

TicketPilot demonstrates how an LLM can interact with external application logic instead of relying only on its own generated knowledge.

When a user asks about an order, Gemini can request the `lookup_order_status()` function. The Python application executes that function, retrieves the matching order record, and sends the result back to Gemini to generate a final response.

## Features

- Gemini-powered natural language understanding.
- Function calling with a custom Python function.
- Structured function declaration using the Gemini SDK.
- Order lookup using sample order records.
- Handles existing and non-existent order IDs.
- Returns actual tool results to the model.
- Environment-variable-based API key management.

## Tech Stack

- Python 3.12
- Google Gemini API
- `google-genai`
- `python-dotenv`

## How It Works

1. The user asks an order-related question.
2. Gemini analyzes the request and decides whether to call the order lookup function.
3. Gemini generates a structured function call with the required order ID.
4. Python executes `lookup_order_status(order_id)`.
5. The application sends the function result back to Gemini.
6. Gemini generates a final response based on the retrieved data.

## Project Structure

```text
ticketpilot/
│
├── main.py
├── tools.py
├── requirements.txt
├── README.md
├── .gitignore
└── .env  (not committed)
```

## Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/sam-uelt50/ticketpilot-ai-support-agent.git
cd ticketpilot-ai-support-agent
```

### 2. Create a virtual environment

Windows PowerShell:

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```powershell
pip install -r requirements.txt
```

### 4. Configure your Gemini API key

Create a `.env` file in the project root:

```env
GEMINI_API_KEY=your_gemini_api_key_here
```

Replace the placeholder with your own Gemini API key.

Never commit your `.env` file or expose your API key publicly.

### 5. Run TicketPilot

```powershell
python main.py
```

Enter an order-related question when prompted.

Example:

```text
Ask about an order: What's the status of order A123?
```

## Example Tests

### Existing order

**Input:**

```text
What's the status of order A123?
```

**Expected result:**

The agent retrieves order A123 and reports its shipping status and estimated delivery date using the Python tool result.

### Non-existent order

**Input:**

```text
What's the status of order X999?
```

**Expected result:**

The agent reports that the order was not found instead of inventing order information.

## Learning Outcomes

Through this project, I practiced:

- Connecting Python applications to an LLM API.
- Defining function schemas for tool calling.
- Understanding model-generated function calls.
- Executing tools in application code.
- Passing tool results back to an LLM.
- Building responses grounded in retrieved application data.

## Current Scope

TicketPilot currently uses a small in-memory dataset of sample orders. It is a learning project demonstrating the core tool-calling workflow, not a connection to a live order management system.

## Author

**Samuel Tesema**

Electrical & Computer Engineer | AI Automation Developer

[GitHub](https://github.com/sam-uelt50)
