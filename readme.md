# My First AI Agents

Small projects built while learning AI agents with Python and the Gemini API.

| File | What it does |
|------|--------------|
| `chatbot.py` | Pizza shop support chatbot with memory, restricted to menu and hours |
| `extract_order.py` | Turns messy customer messages into structured order data |
| `agent.py` | Agent that calls tools to look up order status and menu prices |

## Run it
1. `pip install google-genai python-dotenv`
2. Create a `.env` file with `GEMINI_API_KEY=your_key`
3. `python agent.py`
