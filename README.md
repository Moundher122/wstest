# Django Channels WebSocket Broadcast Project

This project demonstrates Django Channels with Redis as the channel layer, broadcasting messages to 3000 connected clients every 10 seconds.

## Features

- Django 5.2 with Channels 4.0
- Redis channel layer for message distribution
- WebSocket consumer that adds clients to a broadcast group
- Periodic broadcaster that sends messages every 10 seconds
- Docker Compose setup for easy deployment
- Test client script to simulate 3000 concurrent connections

## Setup and Running

### Using Docker Compose (Recommended)

1. Build and start all services:
```bash
docker-compose up --build
```

This will start three services:
- `redis`: Redis server on port 6379
- `web`: Django Channels server on port 8000
- `broadcaster`: Periodic message broadcaster

2. In a separate terminal, run the test clients:
```bash
docker compose exec web python3 test_clients.py
```

## How It Works

1. **WebSocket Consumer** (`chat/consumers.py`):
   - Accepts WebSocket connections
   - Adds each client to the `broadcast_group`
   - Listens for broadcast messages from the channel layer
   - Sends messages to connected clients

2. **Broadcaster** (`chat/management/commands/broadcast.py`):
   - Runs as a separate process/service
   - Every 10 seconds, sends a message to the `broadcast_group`
   - Uses the channel layer to distribute messages to all consumers

3. **Test Clients** (`test_clients.py`):
   - Creates 3000 concurrent WebSocket connections
   - Each client listens for messages and prints them
   - Demonstrates the broadcast functionality at scale

## Configuration

- **Broadcast interval**: Edit `chat/management/commands/broadcast.py` (line with `await asyncio.sleep(10)`)
- **Number of test clients**: Edit `test_clients.py` (variable `num_clients`)
- **Redis host**: Set `REDIS_HOST` environment variable (default: `redis` in Docker, `localhost` otherwise)

## Sample Statistics

```
CONTAINER ID   NAME                   CPU %     MEM USAGE / LIMIT     MEM %     NET I/O           BLOCK I/O        PIDS
43d19d7d4d1e   wstest-web-1           0.17%     203.1MiB / 7.807GiB   2.54%     2.7MB / 4.1MB     27.9MB / 594kB   18
e6480467ed6d   wstest-broadcaster-1   0.00%     69.14MiB / 7.807GiB   0.86%     693kB / 658kB     14.9MB / 594kB   2
97259b75fe1a   wstest-redis-1         1.32%     26.71MiB / 7.807GiB   0.33%     4.76MB / 3.39MB   23.9MB / 0B      6
```
