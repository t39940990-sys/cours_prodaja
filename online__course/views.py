from rest_framework.decorators import api_view
from rest_framework.response import Response

@api_view(['GET'])
def api_root(request):
    return Response({
        "courses": request.build_absolute_uri('/api/courses/'),
        "course_detail": request.build_absolute_uri('/api/courses/1/'),
        "users": request.build_absolute_uri('/api/users/'),
        "enrollments": request.build_absolute_uri('/api/enrollments/'),
        "docs": request.build_absolute_uri('/api/docs/'),
    })
