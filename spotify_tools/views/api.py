from ninja import NinjaAPI
from spotify_tools.views.debug.router import debug_router

api = NinjaAPI(urls_namespace="spotify_tools")

api.add_router("/debug", debug_router)
