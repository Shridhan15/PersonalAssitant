import os
from langchain_community.tools import DuckDuckGoSearchRun
from composio_langchain import Action, ComposioToolSet, App
from .internal_tools import calculator, get_stock_price, get_current_time, get_weather
from .google_cal import create_calendar_event

# Initialize Composio
composio_toolset = ComposioToolSet(api_key=os.getenv("COMPOSIO_API_KEY"))

# Fetch Gmail and GitHub tools via Composio
gmail_tools = composio_toolset.get_tools(apps=[App.GMAIL])
github_tools = composio_toolset.get_tools(apps=[App.GITHUB])

# Combine all tools into a single list
tools = [
    DuckDuckGoSearchRun(region="us-en"),
    calculator,
    get_stock_price,
    get_current_time,
    get_weather,
    create_calendar_event
] + gmail_tools + github_tools