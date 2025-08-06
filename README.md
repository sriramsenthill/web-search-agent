# Web Search Agent

This project demonstrates a simple AI agent built using the `agno` library, integrated with Google's Gemini model and Tavily tools for web searching. The agent can process user queries, such as fetching cryptocurrency prices and providing trading suggestions based on recent activity.

## Description

The script initializes an AI agent that leverages the Gemini language model for reasoning and Tavily for advanced web searches. It loads API keys from environment variables, sets up the agent with specified tools, and executes a sample query about Solana's price and buying recommendations.

Key features:
- Integrates with Gemini for AI-driven responses.
- Uses Tavily for markdown-formatted web search results.
- Configurable via environment variables for API keys.

## Installation

1. Ensure you have Python 3.11 or higher installed.
2. Clone the repository or download the script.
3. Install dependencies using uv and the provided requirements:

   ```bash
   pip install uv
   ```

   ```bash
   uv sync
   ```

4. Create a `.env` file in the project root with your API keys:

   ```
   GOOGLE_API_KEY=your_google_api_key_here
   TAVILY_API_KEY=your_tavily_api_key_here
   ```

## Usage

1. Load the environment variables using `python-dotenv`.
2. Initialize the `Agent` with the Gemini model and Tavily tools.
3. Pass a user query to the agent and print the response.

### Example Code

```python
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
```

Run the script with:

```bash
uv run main.py
```

This will execute the sample query and display the agent's response in markdown format, including any tool calls if `show_tool_calls=True`.

## Dependencies

- **agno**: Core library for agent and tool integration.
- **google-api-python-client**: For Google API interactions.
- **python-dotenv**: To load environment variables from `.env` files.
- **requests**: For HTTP requests in tools.
- **openai**: Optional for additional AI integrations.
- **aiohttp**: For asynchronous HTTP requests.
- **pandas**: For potential data manipulation.
- **tavily-python** (>=0.7.10): Tavily search tools.
- **google-genai** (>=1.28.0): Google Generative AI integration.

## Configuration

- **Model**: Uses Gemini "gemini-2.0-flash-exp" by default. Update the `id` if needed.
- **Tools**: Tavily configured for advanced search with markdown output and a max token limit of 8000.
- **Environment Variables**: Ensure `GOOGLE_API_KEY` and `TAVILY_API_KEY` are set correctly to avoid errors.

## Notes

- This is a basic demonstration. Expand the agent with more tools or models as needed.
- For production use, handle API rate limits and errors gracefully.
- The sample query focuses on cryptocurrency data, which can be volatile—always verify with real-time sources.