import asyncio



async def get_llm_response():
    print("Requesting LLM response...")
    await asyncio.sleep(2)
    return "LLM response received."


async def search_information():
    print("Searching information...")
    await asyncio.sleep(3)
    return "Search completed."


async def get_database_data():
    print("Getting database data...")
    await asyncio.sleep(1)
    return "Database data received."


async def main():
    results = await asyncio.gather(
        get_llm_response(),
        search_information(),
        get_database_data()
    )

    print(results)


asyncio.run(main())







# # Asynchrone Programming. While Python waits for the current task to be completed, in the meanwhile, it can do the upcoming tasks.

# async def get_agent_data():
    # await asyncio.sleep(.5)

#     print("Connecting to LLM...")

#     await asyncio.sleep(3)

#     print("LLM response received.")


# async def start_agent():
#     print("Starting agent...")

#     await get_agent_data()

#     await asyncio.sleep(.5)

#     print("Agent ready.")


# asyncio.run(start_agent())








# # Synchronous Programming. Python will start the next task when the current task is done

# def get_agent_data():
#     print("Getting agent data...")
#     print("Agent data received.")


# def start_agent():
#     print("Starting agent...")
#     get_agent_data()
#     print("Agent ready.")


# start_agent()
