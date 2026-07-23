from django.contrib.auth import authenticate
from django.contrib.auth.models import User

from rest_framework import viewsets, status
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated, AllowAny
from rest_framework.response import Response
from rest_framework.authtoken.models import Token

from .models import Book, Muallif
from .serializers import BookSerializer, MuallifSerializer


class BookViewSet(viewsets.ModelViewSet):
    queryset = Book.objects.all().order_by('-id')
    serializer_class = BookSerializer
    permission_classes = [IsAuthenticated]


class MuallifViewSet(viewsets.ModelViewSet):
    queryset = Muallif.objects.all().order_by('-id')
    serializer_class = MuallifSerializer
    permission_classes = [IsAuthenticated]


@api_view(['POST'])
@permission_classes([AllowAny])
def register(request):
    username = request.data.get('username')
    password = request.data.get('password')

    if not username or not password:
        return Response(
            {
                'error': 'Username va password kiritilishi shart'
            },
            status=status.HTTP_400_BAD_REQUEST
        )

    if User.objects.filter(username=username).exists():
        return Response(
            {
                'error': 'Bu username allaqachon mavjud'
            },
            status=status.HTTP_400_BAD_REQUEST
        )

    user = User.objects.create_user(
        username=username,
        password=password
    )

    token = Token.objects.create(user=user)

    return Response(
        {
            'message': 'Ro‘yxatdan o‘tish muvaffaqiyatli',
            'username': user.username,
            'token': token.key
        },
        status=status.HTTP_201_CREATED
    )


@api_view(['POST'])
@permission_classes([AllowAny])
def login(request):
    username = request.data.get('username')
    password = request.data.get('password')

    user = authenticate(
        username=username,
        password=password
    )

    if user is None:
        return Response(
            {
                'error': 'Username yoki password noto‘g‘ri'
            },
            status=status.HTTP_401_UNAUTHORIZED
        )

    token, created = Token.objects.get_or_create(user=user)

    return Response(
        {
            'message': 'Login muvaffaqiyatli',
            'username': user.username,
            'token': token.key
        }
    )


@api_view(['POST'])
@permission_classes([IsAuthenticated])
def logout(request):
    try:
        request.user.auth_token.delete()
    except Token.DoesNotExist:
        pass

    return Response(
        {
            'message': 'Logout muvaffaqiyatli'
        }
    )