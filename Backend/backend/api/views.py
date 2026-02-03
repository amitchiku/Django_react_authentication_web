from django.shortcuts import render
from django.core.mail import EmailMultiAlternatives
from rest_framework import generics, status
from rest_framework.permissions import AllowAny
from rest_framework_simplejwt.views import TokenObtainPairView
from rest_framework_simplejwt.tokens import RefreshToken
from rest_framework.response import Response
from api import serializer as api_serializer
from userauths.models import User, Profile
from django.template.loader import render_to_string
import random


def generate_random_otp(length=7):
    return ''.join(str(random.randint(0, 9)) for _ in range(length))


class MyTokenObtainPairView(TokenObtainPairView):
    serializer_class = api_serializer.Mytokenserializer


class RegisterView(generics.CreateAPIView):
    queryset = User.objects.all()
    permission_classes = [AllowAny]
    serializer_class = api_serializer.RegisterSerializer


class PasswordResetEmailVerifyApiView(generics.RetrieveAPIView):
    permission_classes = [AllowAny]
    serializer_class = api_serializer.Userserializer

    def get_object(self):
        email = self.kwargs['email']
        user = User.objects.filter(email=email).first()

        if user:
            user.otp = generate_random_otp()
            user.save()

            refresh = RefreshToken.for_user(user)
            refresh_token = str(refresh.access_token)

            uuidb64 = user.pk

            link = (
                f"http://localhost:5173/create-new-password/"
                f"?otp={user.otp}&uuidb64={uuidb64}&refresh_token={refresh_token}"
            )

            context = {
                "link": link,
                "username": user.username
            }

            subject = "password reset successfull"
            text_body = render_to_string("email/password_reset.txt", context)
            html_body = render_to_string("email/password_reset.html", context)

            msg = EmailMultiAlternatives(
                subject=subject,
                from_email="amitchiku2006@gmail.com",
                to=[user.email],
                body=text_body,
            )

            msg.attach_alternative(html_body,"text/html")
            msg.send()

            

            print("link ======", link)

        return user


# ✅ MUST be top-level (no indentation)
class PasswordChangeApiView(generics.CreateAPIView):
    permission_classes = [AllowAny]
    serializer_class = api_serializer.Userserializer

    def create(self, request, *args, **kwargs):
        otp = request.data['otp']
        uuidb64 = request.data['uuidb64']
        password = request.data['password']

        user = User.objects.filter(id=uuidb64, otp=otp).first()

        if not user:
            return Response(
                {"message": "user does not exist"},
                status=status.HTTP_400_BAD_REQUEST
            )

        user.set_password(password)
        user.otp = ""
        user.save()

        return Response(
            {"message": "password changed successfully"},
            status=status.HTTP_201_CREATED
        )
