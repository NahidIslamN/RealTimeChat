from django.urls import re_path
from .consumers import MyRawWebSocketConsumer, MyRawWebSocketConsumerSyn

websocket_urlpeterrns = [

    re_path("ws/asc/", MyRawWebSocketConsumer.as_asgi()),
    re_path("ws/sc/", MyRawWebSocketConsumerSyn.as_asgi())

]