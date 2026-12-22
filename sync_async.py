import asyncio


# Asynchrone Programming. While Python waits for the current task to be completed, in the meanwhile, it can do the upcoming tasks.


async def get_agent_data():
    await asyncio.sleep(.5)

    print("Connecting to LLM...")

    await asyncio.sleep(3)

    print("LLM response received.")


async def start_agent():
    print("Starting agent...")

    await get_agent_data()

    await asyncio.sleep(.5)

    print("Agent ready.")


asyncio.run(start_agent())








# # Synchronous Programming. Python will start the next task when the current task is done


# def get_agent_data():
#     print("Getting agent data...")
#     print("Agent data received.")


# def start_agent():
#     print("Starting agent...")
#     get_agent_data()
#     print("Agent ready.")


# start_agent()
