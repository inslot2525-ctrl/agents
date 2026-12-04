"""Run the OpenAI Agents SDK on Gemini.

Importing this module points every agent at Google's OpenAI-compatible endpoint,
using GEMINI_API_KEY from .env. It also provides a web_search tool, because OpenAI's
hosted WebSearchTool only works with OpenAI models.
"""

import os

from ddgs import DDGS
from dotenv import load_dotenv
from openai import AsyncOpenAI
from agents import function_tool, set_default_openai_api, set_default_openai_client, set_tracing_disabled

load_dotenv(override=True)

GEMINI_BASE_URL = "https://generativelanguage.googleapis.com/v1beta/openai/"
DEFAULT_MODEL = "gemini-flash-lite-latest"

gemini_client = AsyncOpenAI(base_url=GEMINI_BASE_URL, api_key=os.getenv("GEMINI_API_KEY"))
set_default_openai_client(gemini_client, use_for_tracing=False)
set_default_openai_api("chat_completions")  # Gemini speaks Chat Completions, not the Responses API
set_tracing_disabled(True)  # traces upload to OpenAI's dashboard, which needs an OpenAI key


@function_tool
def web_search(query: str) -> str:
    """Search the web and return the top results, each with its title, link and snippet."""
    results = DDGS().text(query, max_results=5)
    return "\n\n".join(f"{r['title']}\n{r['href']}\n{r['body']}" for r in results)
