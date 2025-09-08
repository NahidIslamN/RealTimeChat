from channels.consumer import AsyncConsumer, SyncConsumer, async_to_sync
import json



class MyRawWebSocketConsumerSyn(SyncConsumer):
    def websocket_connect(self, event):
        async_to_sync(self.channel_layer.group_add)("programmers", self.channel_name)

        # You must send the raw protocol accept message manually
        self.send({
            "type": "websocket.accept"
        })

    def websocket_receive(self, event):
        async_to_sync(self.channel_layer.group_send)(
            "programmers",
            {
                "type": "chat.message",
                "message": event["text"]
            }
        )

    def chat_message(self, event):
        self.send({
            "type": "websocket.send",
            "text": event["message"]
        })

    def websocket_disconnect(self, event):
        self.channel_layer.group_discard("programmers", self.channel_name)




class MyRawWebSocketConsumer(AsyncConsumer):
    async def websocket_connect(self, event):
        await self.channel_layer.group_add("programmers", self.channel_name)

        # You must send the raw protocol accept message manually
        await self.send({
            "type": "websocket.accept"
        })

    async def websocket_receive(self, event):
        await self.channel_layer.group_send(
            "programmers",
            {
                "type": "chat.message",
                "message": event["text"]
            }
        )

    async def chat_message(self, event):
        await self.send({
            "type": "websocket.send",
            "text": event["message"]
        })

    async def websocket_disconnect(self, event):
        await self.channel_layer.group_discard("programmers", self.channel_name)
