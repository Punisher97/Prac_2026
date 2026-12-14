import asyncio


async def prod(q1):
    for counter in range(5):
        value = f"value_{counter}"
        await q1.put(value)
        print(f"prod: put {value} to q1")
        await asyncio.sleep(1)


async def mid(q1, q2):
    while True:
        value = await q1.get()
        print(f"mid: got {value} from q1")
        await q2.put(value)
        print(f"mid: put {value} to q2")


async def cons(q2):
    while True:
        value = await q2.get()
        print(f"cons: got {value} from q2")


async def main():
    q1 = asyncio.Queue()
    q2 = asyncio.Queue()

    async with asyncio.TaskGroup() as group:
        mid_task = group.create_task(mid(q1, q2))
        cons_task = group.create_task(cons(q2))
        prod_task = group.create_task(prod(q1))

        await prod_task
        mid_task.cancel()
        cons_task.cancel()


asyncio.run(main())
