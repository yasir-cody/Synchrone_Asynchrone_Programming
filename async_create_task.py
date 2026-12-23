import asyncio



async def get_llm_response():
    print("Requesting llm response...")
    await asyncio.sleep(3)
    print("Requesting response received.")


async def search_information():
    print("Searching for information...")
    await asyncio.sleep(2)
    print("Information received.")


async def get_database_data():
    print("Getting database data...")
    await asyncio.sleep(1)
    print("Database data received.")


async def main():

    llm_task = asyncio.create_task(get_llm_response())

    search_task = asyncio.create_task(search_information())
    
    data_task = asyncio.create_task(get_database_data())

    print("Agent is processing other work.")

    await llm_task
    await search_task
    await data_task

    print("All tasks completed.")


asyncio.run(main())
