import asyncio


async def squarer(value):
    return value**2


async def doubler(value):
    return 2 * value


async def main():
    numbers = eval(input())

    async with asyncio.TaskGroup() as group:
        square_tasks = [group.create_task(squarer(value)) for value in numbers]
    squares = [task.result() for task in square_tasks]

    async with asyncio.TaskGroup() as group:
        double_tasks = [group.create_task(doubler(value)) for value in squares]
    result = [task.result() for task in double_tasks]

    print(result)

asyncio.run(main())