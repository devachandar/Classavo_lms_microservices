def is_admin(request):

    return (
        "admin"
        in request.roles
    )


def is_instructor(request):

    return (
        "instructor"
        in request.roles
    )


def is_student(request):

    return (
        "student"
        in request.roles
    )
    
def is_course_service(request):

    return (
        request.client_id
        == "course-service"
    )