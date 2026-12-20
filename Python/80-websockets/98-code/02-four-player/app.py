import asyncio

from websockets.asyncio.server import serve
from websockets.exceptions import ConnectionClosedOK

import json
from connect4 import PLAYER1, PLAYER2


async def handler(websocket):
    # 1- 
    # while True:
    #     try:
    #         message = await websocket.recv()
    #     except ConnectionClosedOK:
    #         break
    #     print(message)

    # 2-replacing the above behaviour with below websocket provided code snippet
    # async for message in websocket:
    #     print(message)
    # 3-
    for player, column, row in [
        (PLAYER1, 3, 0),
        (PLAYER2, 3, 1),
        (PLAYER1, 4, 0),
        (PLAYER2, 4, 1),
        (PLAYER1, 2, 0),
        (PLAYER2, 1, 0),
        (PLAYER1, 5, 0),
    ]:
        event = {
            "type": "play",
            "player": player,
            "column": column,
            "row": row,
        }
        await websocket.send(json.dumps(event))
        await asyncio.sleep(0.5)
    event = {
        "type": "win",
        "player": PLAYER1,
    }
    await websocket.send(json.dumps(event))

async def main():
    server = await serve(handler, "", 8001)
    await server.serve_forever()


if __name__ == "__main__":
    asyncio.run(main())