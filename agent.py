from google.adk.agents import Agent

from demo2agent.tools import (
    calculator,
    currency_converter,
    get_weather,
    interview_questions,
    research_topic,
)

root_agent = Agent(
    name="assistant",
    model="gemini-2.5-flash",
    description="AI assistant with multiple tools.",

    instruction="""
    You are a helpful AI assistant.

    - Use calculator for mathematical calculations.
    - Use currency_converter for currency conversion.
    - Use get_weather for weather information.
    - Use interview_questions for interview preparation.
    - Use research_topic for web research.
    """,

    tools=[
        calculator,
        currency_converter,
        get_weather,
        interview_questions,
        research_topic,
    ],
)