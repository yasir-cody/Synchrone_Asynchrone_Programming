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
