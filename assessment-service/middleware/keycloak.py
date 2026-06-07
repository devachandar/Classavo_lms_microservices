# middleware/keycloak.py

import json
import requests

from jose import jwt
from django.http import JsonResponse


KEYCLOAK_URL = "http://localhost:8080"
REALM = "classavo"

JWKS_URL = (
    f"{KEYCLOAK_URL}/realms/{REALM}/protocol/openid-connect/certs"
)

ISSUER = (
    f"{KEYCLOAK_URL}/realms/{REALM}"
)


class KeycloakJWTMiddleware:

    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):

        if request.path.startswith("/admin"):
            return self.get_response(request)

        auth_header = request.headers.get(
            "Authorization"
        )

        if not auth_header:

            return JsonResponse(
                {
                    "error":
                    "Authorization header missing"
                },
                status=401,
            )

        try:

            token = auth_header.split(
                " "
            )[1]

            jwks = requests.get(
                JWKS_URL
            ).json()

            header = jwt.get_unverified_header(
                token
            )

            kid = header["kid"]

            key = next(
                (
                    k
                    for k in jwks["keys"]
                    if k["kid"] == kid
                ),
                None,
            )

            if not key:

                return JsonResponse(
                    {
                        "error":
                        "Invalid signing key"
                    },
                    status=401,
                )

            payload = jwt.decode(
                token,
                key,
                algorithms=["RS256"],
                issuer=ISSUER,
                options={
                    "verify_aud": False
                },
            )

            request.user_id = payload.get(
                "sub"
            )

            request.username = payload.get(
                "preferred_username"
            )

            request.email = payload.get(
                "email"
            )
            
            request.client_id = payload.get(
                "client_id"
            )

            request.preferred_username = payload.get(
                "preferred_username"
            )

            request.roles = (
                payload
                .get(
                    "realm_access",
                    {}
                )
                .get(
                    "roles",
                    []
                )
            )

        except Exception as e:

            return JsonResponse(
                {
                    "error":
                    str(e)
                },
                status=401,
            )

        return self.get_response(
            request
        )   