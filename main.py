from agno.agent import Agent
from agno.tools.tavily import TavilyTools
from agno.models.google import Gemini
import os
from dotenv import load_dotenv

load_dotenv()

GOOGLE_API_KEY = os.getenv('GOOGLE_API_KEY')
TAVILY_API_KEY = os.getenv('TAVILY_API_KEY')

if not GOOGLE_API_KEY:
    raise ValueError("GOOGLE_API_KEY not set")

if not TAVILY_API_KEY:
    raise ValueError("TAVILY_API_KEY not set")

agent = Agent(
    model=Gemini(id="gemini-2.0-flash-exp", api_key=GOOGLE_API_KEY),
    tools=[TavilyTools(
        search=True,
        max_tokens=8000,
        search_depth="advanced",
        format="markdown",
        api_key=TAVILY_API_KEY  # Pass the Tavily API key
    )],
    show_tool_calls=True
)

user_query = "What was solana's price yesterday? give me suggestions if i should buy solana conisdering last 1 week trading activity!"
agent.print_response(user_query, markdown=True)