import requests
from .keycloak_client import (
    get_service_token
)


COURSE_SERVICE_URL = (
    "http://localhost:8000"
)


def get_course(
    course_id
):

    token = (
        get_service_token()
    )

    response = requests.get(
        f"{COURSE_SERVICE_URL}/api/internal/courses/{course_id}/",
        headers={
            "Authorization":
                f"Bearer {token}"
        },
    )

    if response.status_code != 200:
        return None

    return response.json()