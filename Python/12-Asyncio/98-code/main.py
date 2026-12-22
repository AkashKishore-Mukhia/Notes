import asyncio
import time

# ============================================================
# asyncio
# ============================================================


# coroutine / async function
async def async_sleep(opr, time):
    print('fetching ', opr)
    await asyncio.sleep(time)
    print(opr, 'operation completed!')

async def main():
    start = time.time()
    # task1 = asyncio.create_task(async_sleep('API', 5))
    # task2 = asyncio.create_task(async_sleep('DB', 3))
    # await task1
    # await task2
    
    ## expected output
    # fetching  API
    # fetching  DB
    # DB operation completed!
    # API operation completed!
    # total time: 5.002004384994507

    ## we can use gather to schedule coroutines concurently
    # await asyncio.gather(async_sleep('API', 5), async_sleep('DB', 3))

    # timeout for a coroutine
    try:
        await asyncio.gather(asyncio.wait_for(async_sleep('API', 5), 4), async_sleep('DB', 3))
    except asyncio.TimeoutError:
        print('Encountered timeout error')
    print('total time:', time.time() - start)

    ## expected output:
    # fetching  API
    # fetching  DB
    # DB operation completed!
    # Encountered timeout error
    # total time: 4.001732349395752

    # async for


if __name__ == '__main__':
    asyncio.run(main())

