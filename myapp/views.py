from rest_framework import status
from rest_framework.response import Response
from django.contrib.auth.models import User
from rest_framework.decorators import api_view,permission_classes
from rest_framework.permissions import AllowAny


@api_view(['POST','GET'])
@permission_classes([AllowAny])
def register_view(request):
    if request.method == 'POST':
        username = request.data.get('username')
        email = request.data.get('email')
        password = request.data.get('password')
        print(username,email,password)
        try:
            user = User.objects.create_user(
                username=username,
                email=email,
                password=password,
            )
            user.save()
            return Response({'msg':"User registered successfully"},status=status.HTTP_201_CREATED)
        except Exception as e:
            print(e)
            return Response(e)
