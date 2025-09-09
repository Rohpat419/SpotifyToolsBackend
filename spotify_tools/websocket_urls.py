from django.urls import path
from spotify_tools.views.websocket.ping_consumer import PingConsumer

websocket_urlpatterns = [
    path("api/ws/ping/", PingConsumer.as_asgi()),
]
