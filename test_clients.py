#!/usr/bin/env python3
"""
Test script that creates 50 WebSocket clients to connect to the Django Channels server.
Each client will connect and listen for broadcast messages.
"""

import asyncio
import websockets
import json


async def client_connection(client_id, uri):
    """Connect a single client to the WebSocket server"""
    try:
        async with websockets.connect(uri) as websocket:
            print(f"Client {client_id}: Connected")

            # Listen for messages
            async for message in websocket:
                data = json.loads(message)
                print(f"Client {client_id}: Received - {data}")

    except Exception as e:
        print(f"Client {client_id}: Error - {e}")


async def main():
    """Create and manage 50 concurrent WebSocket clients"""
    uri = "ws://localhost:8000/ws/chat/"
    num_clients = 3000

    print(f"Starting {num_clients} WebSocket clients...")
    print(f"Connecting to: {uri}")
    print("-" * 50)

    # Create 50 concurrent client connections
    tasks = [client_connection(i + 1, uri) for i in range(num_clients)]

    # Run all clients concurrently
    await asyncio.gather(*tasks, return_exceptions=True)


if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("\nShutting down clients...")
