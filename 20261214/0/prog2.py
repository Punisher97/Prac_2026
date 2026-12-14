import asyncio


evsnd = asyncio.Event()
evmid0 = asyncio.Event()
evmid1 = asyncio.Event()


async def snd():
    evsnd.set()
    print("snd: generated evsnd")


async def mid(k):
    await evsnd.wait()
    print(f"mid{k}: received evsnd")

    event = evmid0 if k == 0 else evmid1
    event.set()
    print(f"mid{k}: generated evmid{k}")


async def rcv():
    await evmid0.wait()
    print("rcv: received evmid0")

    await evmid1.wait()
    print("rcv: received evmid1")


async def main():
    async with asyncio.TaskGroup() as group:
        group.create_task(rcv())
        group.create_task(mid(1))
        group.create_task(mid(0))
        group.create_task(snd())


asyncio.run(main())
