from django.urls import path
from rest_framework.routers import DefaultRouter

from .views import (
    BookViewSet,
    MuallifViewSet,
    register,
    login,
    logout,
)


router = DefaultRouter()

router.register(
    'books',
    BookViewSet,
    basename='books'
)

router.register(
    'authors',
    MuallifViewSet,
    basename='authors'
)


urlpatterns = router.urls + [
    path(
        'register/',
        register,
        name='register'
    ),

    path(
        'login/',
        login,
        name='login'
    ),

    path(
        'logout/',
        logout,
        name='logout'
    ),
]