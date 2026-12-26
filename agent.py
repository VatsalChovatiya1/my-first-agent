from dotenv import load_dotenv
load_dotenv()

from google import genai
from google.genai import types

ORDERS = {
    "1001": "Out for delivery, arriving in 15 minutes",
    "1002": "Being prepared in the kitchen",
    "1003": "Delivered",
}

def get_order_status(order_id: str) -> str:
    """Look up the status of a customer's order using its order ID."""
    print(f"   [tool called: get_order_status({order_id})]")
    return ORDERS.get(order_id, "Order not found")

PRICES = {
    "margherita": 250,
    "farmhouse": 350,
    "garlic bread": 120,
}

def get_price(item: str) -> str:
    """Look up the price in rupees of a menu item by its name."""
    print(f"   [tool called: get_price({item})]")
    price = PRICES.get(item.lower())
    if price is None:
        return "Item not on the menu"
    return f"{price} rupees"

client = genai.Client()

chat = client.chats.create(
    model="gemini-3.5-flash-lite",
    config=types.GenerateContentConfig(
        system_instruction=(
           "You are a support agent for Ravi's Pizza Shop. "
            "When a customer asks about an order, use the get_order_status tool. "
            "When a customer asks about a price, use the get_price tool. "
            "Never guess an order status or a price."
        ),
        tools=[get_order_status, get_price],
    ),
)

print("Agent ready. Type 'quit' to exit.")
while True:
    user_input = input("You: ")
    if user_input.lower() == "quit":
        break
    response = chat.send_message(user_input)
    print("Bot:", response.text)