from django.contrib.auth.password_validation import validate_password
from rest_framework.serializers import ModelSerializer
from django.forms import EmailField, fields
from rest_framework.authentication import TokenAuthentication
from django.contrib.auth.models import User
from rest_framework import serializers
from userauths.models import User, Profile
from rest_framework_simplejwt.serializers import TokenObtainPairSerializer
# it is import for coustimize the jwt token field


class Mytokenserializer(TokenObtainPairSerializer):
    @classmethod
    def get_token(cls, user):
        token = super().get_token(user)

        token['full_name'] = user.full_name
        token['email'] = user.email 
        token['username'] = user.username

        return token
    
class RegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(
        write_only=True,
        required=True,
        validators=[validate_password]
    )
    # it is used for to tell the password strength and also the password level
    password2 = serializers.CharField(
        write_only=True,
        required=True
    )

    class Meta:
        model = User
        fields = ['full_name', 'username', 'email', 'password', 'password2']

    def validate(self, attrs):
        if attrs['password'] != attrs['password2']:
            raise serializers.ValidationError(
                {"password": "password field did not match"}
            )
        return attrs

    def create(self, validated_data):
        validated_data.pop('password2')

        user = User.objects.create(
            full_name=validated_data['full_name'],
            email=validated_data['email'],
        )

        email_username, _ = user.email.split("@")
        user.username = email_username
        user.set_password(validated_data['password'])
        user.save()

        return user




class Userserializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = '__all__'


class Profileserializer(serializers.ModelSerializer):
    class Meta:
        model = Profile
        fields = '__all__'
