from django.urls import path
from .views import RegisterView, LoginView, PerfilView
from rest_framework_simplejwt.views import TokenRefreshView

urlpatterns = [
    path("registro/", RegisterView.as_view(), name="register"),
    path("login/", LoginView.as_view(), name="login"),
    
    # este es el endpoint de refresh
    path("token/refresh/", TokenRefreshView.as_view(), name="token_refresh"),
    
    path("perfil/", PerfilView.as_view(), name='perfil'),# 👈 protegida
]
