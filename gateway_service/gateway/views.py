from rest_framework.views import APIView
from rest_framework.response import Response
import requests

SERVICES = {
    "courses": "http://localhost:8000",
    "quizzes": "http://localhost:8001",
}


class GatewayView(APIView):

    def dispatch_request(
        self,
        request,
        service,
        path=""
    ):

        base_url = SERVICES.get(service)

        if not base_url:
            return Response(
                {"error": "Unknown service"},
                status=404
            )

        url = f"{base_url}/api/{service}/{path}"

        headers = {
            "Authorization":
                request.headers.get(
                    "Authorization"
                )
        }

        print(
            f"{request.method} -> {url}"
        )

        if request.method == "GET":
            response = requests.get(
                url,
                headers=headers,
                params=request.query_params
            )

        elif request.method == "POST":
            response = requests.post(
                url,
                headers=headers,
                json=request.data
            )

        elif request.method == "PUT":
            response = requests.put(
                url,
                headers=headers,
                json=request.data
            )

        elif request.method == "PATCH":
            response = requests.patch(
                url,
                headers=headers,
                json=request.data
            )

        elif request.method == "DELETE":
            response = requests.delete(
                url,
                headers=headers
            )

        try:
            data = response.json()
        except:
            data = {}

        return Response(
            data,
            status=response.status_code
        )

    def get(self, request, service, path=""):
        return self.dispatch_request(
            request,
            service,
            path
        )

    def post(self, request, service, path=""):
        return self.dispatch_request(
            request,
            service,
            path
        )

    def put(self, request, service, path=""):
        return self.dispatch_request(
            request,
            service,
            path
        )

    def patch(self, request, service, path=""):
        return self.dispatch_request(
            request,
            service,
            path
        )

    def delete(self, request, service, path=""):
        return self.dispatch_request(
            request,
            service,
            path
        )