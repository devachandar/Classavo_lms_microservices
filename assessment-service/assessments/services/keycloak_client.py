import os

import requests
from dotenv import load_dotenv


load_dotenv()

TOKEN_URL = (
    "http://localhost:8080/realms/classavo/protocol/openid-connect/token"
)

CLIENT_ID = os.getenv("KEYCLOAK_CLIENT_ID")

CLIENT_SECRET = os.getenv("KEYCLOAK_CLIENT_SECRET")

def get_service_token():

    response = requests.post(
        TOKEN_URL,
        data={
            "grant_type": "client_credentials",
            "client_id": CLIENT_ID,
            "client_secret": CLIENT_SECRET,
        },
    )

    print(response.status_code)
    print(response.text)

    response.raise_for_status()

    return response.json()["access_token"]