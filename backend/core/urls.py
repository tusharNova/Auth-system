from django.urls import path
from .views import ResgisterView

from rest_framework_simplejwt.views import (
    TokenBlacklistView,
    TokenRefreshView, TokenObtainPairView

)


urlpatterns = [
    path('register/', ResgisterView.as_view(), name='auth_register'),
    path('login/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
]