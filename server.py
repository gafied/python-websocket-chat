import asyncio
import os
import websockets as wbsock

clients = set()

async def broadcast(msg, sender_ws=None):
    if clients:
        await asyncio.gather(*[client.send(msg)
                               for client in clients 
                               if client != sender_ws], 
                               return_exceptions=True)

async def handle_client(websocket):
    clients.add(websocket)
    name = "New Guy"

    try:
        name = await websocket.recv()
        join_msg = f"{name} has joined the chat"
        print(join_msg)
        await broadcast(join_msg, sender_ws=websocket)

        async for msg in websocket:
            fmsg = f"{name}: {msg}"
            print(fmsg)
            await broadcast(fmsg,sender_ws=websocket)

    except wbsock.exceptions.ConnectionClosed:
        pass

    finally: 
        clients.remove(websocket)
        lmsg = f"{name} has left the chat"
        print(lmsg)
        await broadcast(lmsg)

async def main():
    port = int(os.environ.get("PORT", 8080))

    async with wbsock.serve(handle_client, "0.0.0.0", port):
        print(f"Server running on port {port}")
        await asyncio.Future()

if __name__ == "__main__":
    asyncio.run(main())