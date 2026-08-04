import asyncio
import websockets as wbsock

name = input("Choose a username: ")

server_url = "wss://python-websocket-chat-hczt.onrender.com"

async def receive_msg(websocket):
    try:
        async for message in websocket:
            print(f"\n{message}")
    except wbsock.exceptions.ConnectionClosed:
        print("❌ Disconnected from server.")

async def send_msg(websocket):

    await websocket.send(name)
    print("✅ Connected! Type a message and hit Enter.")

    loop = asyncio.get_running_loop()
    while True:
        msg = await loop.run_in_executor(None, input)

        if msg.strip():
            await websocket.send(msg)

async def main():
    try:
        async with wbsock.connect(server_url) as websocket:
            await asyncio.gather(receive_msg(websocket), send_msg(websocket))
    except Exception as e:
        print(f"error: {e}")

if __name__ == "__main__":
    asyncio.run(main())