import base64
import redis.asyncio as aioredis
import uvicorn
from loguru import logger
from fastapi import FastAPI, WebSocket
from config import Auth, Logger, FAPI
from config import Redis as rconf
from starlette.websockets import WebSocketClose

logger.add(Logger.filename)

app = FastAPI()


async def redis_reader(pubsub: aioredis.client.PubSub, websocket: WebSocket):
    try:
        async for message in pubsub.listen():
            if message.get("type") == "message":
                try:
                    await websocket.send_text(message["data"].decode())
                except Exception as ex:
                    # logger.exception(ex)
                    # Выход из цикла при возникновении ошибки отправки данных
                    break
    except aioredis.ConnectionClosedError:
        logger.info("Redis connection closed")
    except Exception as ex: 
        # logger.exception(ex)
        pass

def check_auth(header):
    try:
        auth_data = header.get('Authorization').split(' ')[1]
        login, password = base64.b64decode(auth_data).decode('utf-8').split(':')
        if Auth.auth_list.get(login) == password:
            return True
    except Exception as ex:
        # logger.exception(ex)
        pass
    return False


@app.websocket("/ws")
async def websocket_endpoint(websocket: WebSocket):
    try:
        if not check_auth(websocket.headers):
            return

        await websocket.accept()
        redis = aioredis.from_url(f"redis://{rconf.host}:{rconf.port}")
        async with redis.pubsub() as pubsub:
            await pubsub.subscribe(rconf.channel)
            await redis_reader(pubsub, websocket)
    # except WebSocketClose:
        # logger.info("WebSocket connection closed")
    except Exception as ex: 
        pass
        # logger.exception(ex)

if __name__ == "__main__":
    uvicorn.run(app, host=FAPI.host, port=FAPI.port)
