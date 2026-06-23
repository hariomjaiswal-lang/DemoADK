import asyncio
from dotenv import load_dotenv

from google.adk.runners import Runner
from google.adk.sessions import InMemorySessionService
from google.genai import types

from agent import root_agent

load_dotenv()


async def main():
    session_service = InMemorySessionService()

    session = await session_service.create_session(
        app_name="demo_app",
        user_id="user1"
    )

    runner = Runner(
        agent=root_agent,
        app_name="demo_app",
        session_service=session_service
    )

    while True:
        user_input = input("You: ")

        if user_input.lower() == "exit":
            break

        message = types.Content(
            role="user",
            parts=[types.Part(text=user_input)]
        )

        async for event in runner.run_async(
            user_id="user1",
            session_id=session.id,
            new_message=message
        ):
           print(event)


asyncio.run(main())