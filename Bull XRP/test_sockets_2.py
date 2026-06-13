import time
import datetime
import hmac
import hashlib
import websocket
import json
import certifi
import ssl

api_key = ""
api_secret = ""
url = "wss://stream.bybit.com/v5/public/spot"

# Генерация expires и signature:
expires = int((datetime.datetime.now().timestamp() + 1) * 1000)
message = f"GET/realtime{expires}"
signature = hmac.new(api_secret.encode("utf-8"), message.encode("utf-8"), hashlib.sha256).hexdigest()

# Настройка SSL:
ca_certs_path = certifi.where()
sslopt = {"cert_reqs": ssl.CERT_REQUIRED, "ca_certs": ca_certs_path}

# Создание и запуск WebSocket:
try:
    ws = websocket.create_connection(url, sslopt=sslopt)
    print("Connection opened")

    # Authentication:
    ws.send(json.dumps({"op": "auth", "args": [api_key, expires, signature]}))

    # Ping:
    ws.send(json.dumps({"req_id": "100001", "op": "ping"}))

    # Subscribe:
    ws.send(json.dumps({"op": "subscribe", "args": ["tickers.XRPUSDT", "tickers.ETHUSDT"]}))

    while True:
        result = ws.recv()
        print(f"Received: {result}")

except Exception as e:
    print(f"Error: {e}")
finally:
    if 'ws' in locals() and ws:
        ws.close()
        print("Connection closed")