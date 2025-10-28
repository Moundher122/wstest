import json
import random
import time
from locust import HttpUser, task, between, events
from websocket import create_connection
from websocket import WebSocketException
class WebSocketChatUser(HttpUser):
    wait_time = between(1, 3)  
    host = "http://localhost:8000"
    @task(1)
    def chat_via_ws(self):
        """Simulate opening a chat, sending, and receiving a message (with metrics)."""

        ws_url = "ws://localhost:8000/ws/chat/"  
        start_time = time.time()
        ws = None

        try:
            ws = create_connection(
                ws_url
            )
            connect_time = int((time.time() - start_time) * 1000)
            events.request.fire(
                request_type="WebSocket",
                name="connect_chat",
                response_time=connect_time,
                response_length=0,
            )
            message = {
                "action": "send",
                "message": f"Hi! It’s user-{random.randint(1, 9999)} 🚀",
            }
            send_start = time.time()
            ws.send(json.dumps(message))
            response = ws.recv()
            send_time = int((time.time() - send_start) * 1000)

            # 3️⃣ Record success metrics for message send/receive
            events.request.fire(
                request_type="WebSocket",
                name="send_message",
                response_time=send_time,
                response_length=len(response) if response else 0,
            )

            print(f"💬 Sent: {message['message']}")
            print(f"📩 Received: {response}")

        except WebSocketException as e:
            total_time = int((time.time() - start_time) * 1000)
            events.request.fire(
                request_type="WebSocket",
                name="ws_error",
                response_time=total_time,
                response_length=0,
                exception=e,
            )
            print("⚠️ WebSocket error:", e)

        except Exception as e:
            total_time = int((time.time() - start_time) * 1000)
            events.request.fire(
                request_type="WebSocket",
                name="ws_exception",
                response_time=total_time,
                response_length=0,
                exception=e,
            )
            print("❌ Unexpected WS exception:", e)

        finally:
            if ws:
                try:
                    ws.close()
                except Exception:
                    pass
