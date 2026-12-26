from dotenv import load_dotenv
load_dotenv()

from pydantic import BaseModel
from google import genai
from google.genai import types

class OrderItem(BaseModel):
    name: str
    quantity: int

class Order(BaseModel):
    customer_name: str
    items: list[OrderItem]
    delivery_address: str
    delivery_time: str
    phone_number: str

client = genai.Client()

message = """yo its priya, 2 margherita n 1 garlic bread to my place on mg road, 8ish, phone number= 123456789"""

response = client.models.generate_content(
    model="gemini-3.5-flash-lite",
    contents=f"Extract the order details from this message:\n\n{message}",
    config=types.GenerateContentConfig(
        response_mime_type="application/json",
        response_schema=Order,
    ),
)

order = response.parsed
print("Customer:", order.customer_name)
print("Phone:", order.phone_number)
for item in order.items:
    print(item.quantity, "x", item.name)