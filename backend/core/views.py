from django.shortcuts import render
from rest_framework import generics , status
from rest_framework.response import Response
from .models import CustomUser
from .serializers import RegisterSerialzier
from rest_framework.permissions import AllowAny

class ResgisterView(generics.CreateAPIView):
    queryset = CustomUser.objects.all()
    permission_classes = (AllowAny,)
    serializer_class = RegisterSerialzier
