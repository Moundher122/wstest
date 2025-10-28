import asyncio
import json
from datetime import datetime
from django.core.management.base import BaseCommand
from channels.layers import get_channel_layer


class Command(BaseCommand):
    help = "Broadcasts messages to all connected clients every 10 seconds"

    def handle(self, *args, **options):
        self.stdout.write(self.style.SUCCESS("Starting broadcast service..."))
        asyncio.run(self.broadcast_loop())

    async def broadcast_loop(self):
        channel_layer = get_channel_layer()
        message_count = 0

        while True:
            message_count += 1
            timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            message = f"Broadcast #{message_count} at {timestamp}"

            await channel_layer.group_send(
                "broadcast_group", {"type": "broadcast_message", "message": message}
            )

            self.stdout.write(self.style.SUCCESS(f"Sent: {message}"))

            await asyncio.sleep(10)
