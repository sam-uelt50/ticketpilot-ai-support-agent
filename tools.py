
# Fake order database for TicketPilot

ORDERS = {
    "A123": {
        "order_id": "A123",
        "customer": "John",
        "status": "Shipped",
        "estimated_delivery": "December 26, 2026"
    },
    "B456": {
        "order_id": "B456",
        "customer": "Sarah",
        "status": "Processing",
        "estimated_delivery": "December 29, 2026"
    },
    "C789": {
        "order_id": "C789",
        "customer": "Michael",
        "status": "Delivered",
        "estimated_delivery": "December 20, 2026"
    },
    "D321": {
        "order_id": "D321",
        "customer": "Alice",
        "status": "Out for delivery",
        "estimated_delivery": "December 23, 2026"
    },
    "E654": {
        "order_id": "E654",
        "customer": "David",
        "status": "Cancelled",
        "estimated_delivery": None
    },
    "F987": {
        "order_id": "F987",
        "customer": "Emma",
        "status": "Processing",
        "estimated_delivery": "December 30, 2026"
    }
}


def lookup_order_status(order_id: str) -> dict:
    """
    Look up the current shipping status of an order by its ID.
    """

    order = ORDERS.get(order_id.upper().strip())

    if order is None:
        return {
            "found": False,
            "order_id": order_id,
            "message": "Order not found."
        }

    return {
        "found": True,
        **order
    }
