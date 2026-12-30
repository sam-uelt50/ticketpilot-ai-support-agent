
# tools.py

# --------------------------------------------------
# SAMPLE ORDER DATABASE
# --------------------------------------------------

ORDERS = {
    "A123": {
        "order_id": "A123",
        "customer": "John",
        "email": "john@example.com",
        "status": "Shipped",
        "estimated_delivery": "December 26, 2026"
    },

    "B456": {
        "order_id": "B456",
        "customer": "Sarah",
        "email": "sarah@example.com",
        "status": "Processing",
        "estimated_delivery": "December 28, 2026"
    },

    "C789": {
        "order_id": "C789",
        "customer": "Michael",
        "email": "michael@example.com",
        "status": "Delivered",
        "estimated_delivery": "December 20, 2026"
    },

    "D321": {
        "order_id": "D321",
        "customer": "Alice",
        "email": "alice@example.com",
        "status": "Cancelled",
        "estimated_delivery": None
    },

    "E654": {
        "order_id": "E654",
        "customer": "David",
        "email": "david@example.com",
        "status": "Out for delivery",
        "estimated_delivery": "December 23, 2026"
    },

    "F987": {
        "order_id": "F987",
        "customer": "Emma",
        "email": "emma@example.com",
        "status": "Pending",
        "estimated_delivery": "December 30, 2026"
    }
}


# --------------------------------------------------
# SAMPLE CUSTOMER DATABASE
# --------------------------------------------------

CUSTOMERS = {
    "john@example.com": {
        "name": "John",
        "email": "john@example.com",
        "membership": "Premium"
    },

    "sarah@example.com": {
        "name": "Sarah",
        "email": "sarah@example.com",
        "membership": "Standard"
    },

    "michael@example.com": {
        "name": "Michael",
        "email": "michael@example.com",
        "membership": "Premium"
    },

    "alice@example.com": {
        "name": "Alice",
        "email": "alice@example.com",
        "membership": "Standard"
    },

    "david@example.com": {
        "name": "David",
        "email": "david@example.com",
        "membership": "Standard"
    },

    "emma@example.com": {
        "name": "Emma",
        "email": "emma@example.com",
        "membership": "Premium"
    }
}


# --------------------------------------------------
# TOOL 1: LOOK UP ORDER STATUS
# --------------------------------------------------


def lookup_order_status(order_id: str) -> dict:
    """Look up an order by its ID."""

    if not isinstance(order_id, str) or not order_id.strip():
        return {
            "found": False,
            "error": "INVALID_ORDER_ID",
            "message": "Please provide a valid order ID."
        }

    order_id = order_id.strip().upper()
    order = ORDERS.get(order_id)

    if not order:
        return {
            "found": False,
            "error": "ORDER_NOT_FOUND",
            "order_id": order_id,
            "message": f"No order was found with ID {order_id}."
        }

    return {
        "found": True,
        "order_id": order["order_id"],
        "customer": order["customer"],
        "email": order["email"],
        "status": order["status"],
        "estimated_delivery": order["estimated_delivery"]
    }


def lookup_customer(email: str) -> dict:
    """Look up a customer by email."""

    if not isinstance(email, str) or not email.strip():
        return {
            "found": False,
            "error": "INVALID_EMAIL",
            "message": "Please provide a valid email address."
        }

    email = email.strip().lower()

    if "@" not in email or "." not in email.split("@")[-1]:
        return {
            "found": False,
            "error": "INVALID_EMAIL",
            "email": email,
            "message": "The provided email address is invalid."
        }

    customer = CUSTOMERS.get(email)

    if not customer:
        return {
            "found": False,
            "error": "CUSTOMER_NOT_FOUND",
            "email": email,
            "message": "No customer account was found with this email."
        }

    return {
        "found": True,
        "name": customer["name"],
        "email": customer["email"],
        "membership": customer["membership"]
    }
# --------------------------------------------------
# TOOL 3: CLASSIFY SUPPORT TICKET
# --------------------------------------------------

def classify_ticket_category(text: str) -> str:
    """
    Classify a support ticket using simple keyword matching.

    Returns: billing, shipping, bug, or other.
    """

    if not isinstance(text, str):
        return "other"

    text = text.lower()

    bug_keywords = [
        "crash", "crashes", "error", "bug",
        "not working", "technical issue",
        "reset password", "fails", "failure",
        "exception"
    ]

    billing_keywords = [
        "refund", "payment", "charged",
        "billing", "invoice", "receipt",
        "transaction", "duplicate charge"
    ]

    shipping_keywords = [
        "shipping", "shipment", "package",
        "delivery", "delivered", "tracking",
        "shipped", "dispatch", "courier",
        "arrival", "received"
    ]

    if any(word in text for word in bug_keywords):
        return "bug"

    if any(word in text for word in billing_keywords):
        return "billing"

    if any(word in text for word in shipping_keywords):
        return "shipping"

    return "other"


# --------------------------------------------------
# TOOL 4: CHECK REFUND ELIGIBILITY
# --------------------------------------------------

def check_refund_eligibility(order_id: str) -> dict:
    """
    Check whether an order qualifies for a refund review
    under our mock refund policy.

    Delivered and cancelled orders are eligible.
    """

    if not isinstance(order_id, str) or not order_id.strip():
        return {
            "found": False,
            "eligible": False,
            "message": "A valid order ID is required."
        }

    order_id = order_id.strip().upper()
    order = ORDERS.get(order_id)

    if not order:
        return {
            "found": False,
            "eligible": False,
            "order_id": order_id,
            "message": "Order not found."
        }

    refundable_statuses = ["delivered", "cancelled"]

    eligible = order["status"].lower() in refundable_statuses

    return {
        "found": True,
        "order_id": order_id,
        "status": order["status"],
        "eligible": eligible,
        "message": (
            "Eligible for refund review."
            if eligible
            else "Not eligible yet under the mock refund policy."
        )
    }