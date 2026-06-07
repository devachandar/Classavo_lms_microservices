from django.urls import path
from gateway.views import GatewayView

urlpatterns = [

    path(
        "api/<str:service>/",
        GatewayView.as_view()
    ),

    path(
        "api/<str:service>/<path:path>/",
        GatewayView.as_view()
    ),
]