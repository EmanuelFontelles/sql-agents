"""LLM Configuration - Step 1 of SQL Agent Tutorial.

This module handles LLM provider configuration for both OpenAI and Anthropic.
"""

import os
from typing import Literal
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_anthropic import ChatAnthropic

# Load environment variables
load_dotenv()

LLMProvider = Literal["openai", "anthropic"]


def get_llm(provider: LLMProvider = "openai", model: str | None = None):
    """Get configured LLM based on provider.

    Args:
        provider: Either "openai" or "anthropic"
        model: Optional model name. If not provided, uses defaults:
            - OpenAI: gpt-4o-mini
            - Anthropic: claude-3-5-sonnet-20241022

    Returns:
        Configured LLM instance

    Raises:
        ValueError: If API key is not found in environment
    """
    if provider == "openai":
        api_key = os.getenv("OPENAI_API_KEY")
        if not api_key:
            raise ValueError(
                "OPENAI_API_KEY not found in environment. "
                "Please set it in .env file or environment variables."
            )
        return ChatOpenAI(
            model=model or "gpt-4o-mini",
            temperature=0,
        )

    elif provider == "anthropic":
        api_key = os.getenv("ANTHROPIC_API_KEY")
        if not api_key:
            raise ValueError(
                "ANTHROPIC_API_KEY not found in environment. "
                "Please set it in .env file or environment variables."
            )
        return ChatAnthropic(
            model=model or "claude-3-5-sonnet-20241022",
            temperature=0,
        )

    else:
        raise ValueError(f"Unknown provider: {provider}. Use 'openai' or 'anthropic'.")
