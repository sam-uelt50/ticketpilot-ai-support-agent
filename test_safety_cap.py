from types import SimpleNamespace
from google.genai import types

from main import run_ticket


class FakeModels:

    def __init__(self):
        self.calls = 0

    def generate_content(self, **kwargs):

        self.calls += 1

        model_content = types.Content(
            role="model",
            parts=[
                types.Part.from_text(
                    text="Requesting another tool call."
                )
            ],
        )

        function_call = SimpleNamespace(
            name="classify_ticket_category",
            args={"text": "A deliberately confusing ticket"},
            id=f"fake-call-{self.calls}",
        )

        return SimpleNamespace(
            candidates=[
                SimpleNamespace(content=model_content)
            ],
            function_calls=[function_call],
            text="",
        )


class FakeGeminiClient:

    def __init__(self):
        self.models = FakeModels()


def test_safety_cap():

    fake_client = FakeGeminiClient()

    ticket = {
        "ticket_id": "TEST-CAP",
        "subject": "Confusing support request",
        "body": "Test repeated tool requests.",
        "customer_email": None,
        "order_id": None,
    }

    result = run_ticket(
        ticket,
        fake_client,
        max_tool_rounds=2,
    )

    print("\n--- SAFETY CAP TEST ---")
    print("Model requests:", fake_client.models.calls)
    print("Tool calls:", len(result["tool_calls"]))
    print("Final status:", result["status"])

    assert fake_client.models.calls == 2
    assert result["status"] == "max_tool_rounds_reached"

    print("\nSUCCESS: Safety cap works!")


if __name__ == "__main__":
    test_safety_cap()
