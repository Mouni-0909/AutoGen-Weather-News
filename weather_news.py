
import asyncio
from datetime import date
from dotenv import load_dotenv
from ddgs import DDGS
from autogen_agentchat.agents import AssistantAgent
from autogen_agentchat.ui import Console
from autogen_ext.models.openai import OpenAIChatCompletionClient

load_dotenv()

# Search tool with fallback mechanism
def search_weather_news(city: str) -> str:
    """Retrieve today's weather news, temperature, rainfall and alerts for a city."""

    today = date.today().strftime("%d %B %Y")

    # Search for latest weather news
    try:
        results = DDGS().news(
            f"{city} weather rainfall alerts {today}",
            max_results=5
        )
        if results:
            return str(results)
    except Exception as e:
        print("News search:", e)

    # Fallback to general weather search
    try:
        results = DDGS().text(
            f"{city} weather today temperature rainfall {today}",
            max_results=5
        )
        return str(results)
    except Exception as e:
        print("Web search:", e)
        return "Weather information unavailable."

# Get city name
city = input("Enter city name: ").strip()

# Initialize model
model_client = OpenAIChatCompletionClient(model="gpt-4.1-mini")

# Create weather news agent
agent = AssistantAgent(
    name="weather_news",
    model_client=model_client,
    tools=[search_weather_news],
    reflect_on_tool_use=True,
    system_message=(
        "You are a weather news assistant. "
        "Always use the search tool. "
        "Use only recent results matching the requested city. "
        "Ignore results for other locations. "
        "Respond in exactly 3 short bullet points: "
        "1. Current weather and temperature. "
        "2. Rainfall and weather forecast. "
        "3. Weather alerts or latest weather news. "
        "If any information is missing, say it is unavailable. "
        "Never invent weather details or temperature values. "
        "Do not add headings or extra explanations."
    )
)

# Execute agent
async def main():
    try:
        await Console(agent.run_stream(
            task=f"Provide today's weather news for {city}."
        ))
    finally:
        await model_client.close()

asyncio.run(main())
