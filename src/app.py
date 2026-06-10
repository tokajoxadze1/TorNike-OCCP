import asyncio
import threading
import websockets
from flask import Flask
from . import config
from .handlers import handle_charge_point
from .routes import api

app = Flask(__name__)
app.register_blueprint(api, url_prefix='/api')

async def run_websocket_server():
    async with websockets.serve(handle_charge_point, "0.0.0.0", 9000):
        await asyncio.Future()

def start_background_loop(loop):
    asyncio.set_event_loop(loop)
    loop.run_until_complete(run_websocket_server())

if __name__ == "__main__":
    loop = asyncio.new_event_loop()
    threading.Thread(target=start_background_loop, args=(loop,), daemon=True).start()
    app.run(host="0.0.0.0", port=config.PORT, debug=False)
