from django.urls import path
from rest_framework_simplejwt.views import TokenRefreshView
from api import views as api_views

urlpatterns = [
    path("user/token/", api_views.MyTokenObtainPairView.as_view()),
    path("user/token/refresh/", TokenRefreshView.as_view()),
    path("user/register/", api_views.RegisterView.as_view()),
    path( "user/password-reset/<str:email>/", api_views.PasswordResetEmailVerifyApiView.as_view()),
    path("user/password-change/",api_views.PasswordChangeApiView.as_view() ),
]
