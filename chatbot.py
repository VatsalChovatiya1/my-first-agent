from google import genai
from google.genai import types

client = genai.Client()

chat = client.chats.create(
    model="gemini-3.5-flash-lite",
    config=types.GenerateContentConfig(
        system_instruction="""You are a support agent for Ravi's Pizza Shop.
Only answer questions about our menu and opening hours.
Menu: Margherita 250 rupees, Farmhouse 350 rupees, Garlic Bread 120 rupees.
Open 11am to 10pm every day.
If asked anything else, politely say you can only help with the menu and hours.
Never make up prices or items that are not on the menu.""",
    ),
)

print("Chatbot ready. Type 'quit' to exit.")
while True:
    user_input = input("You: ")
    if user_input.lower() == "quit":
        break
    response = chat.send_message(user_input)
    print("Bot:", response.text)