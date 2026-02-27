from django.shortcuts import render, get_object_or_404
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import IsAuthenticated

from app.settings.models import Settings
from app.settings.serializers import SettingsSerializer

class HelloAPIView(APIView):
    def get(self, request):
        return Response({"message" : "Hello DRF!"})

class PublicSettingsListAPIView(APIView):
    def get(self, request):
        settings = Settings.objects.filter(is_public=True).order_by('key')
        serializer = SettingsSerializer(settings, many=True)
        return Response(serializer.data)

class PublicSettingsDetailAPIView(APIView):
    def get(self, request, key):
        setting = get_object_or_404(Settings, key=key, is_public=True)
        serializer = SettingsSerializer(setting)
        return Response(serializer.data)

class AdminSettingsListAPIView(APIView):
    permission_classes = [IsAuthenticated]
    
    def get(self, request):
        settings = Settings.objects.all().order_by('key')
        serializer = SettingsSerializer(settings, many=True)
        return Response(serializer.data)
    
    def post(self, request):
        serializer = SettingsSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class AdminSettingsDetailAPIView(APIView):
    permission_classes = [IsAuthenticated]
    
    def get(self, request, pk):
        setting = get_object_or_404(Settings, pk=pk)
        serializer = SettingsSerializer(setting)
        return Response(serializer.data)
    
    def put(self, request, pk):
        setting = get_object_or_404(Settings, pk=pk)
        serializer = SettingsSerializer(setting, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    def patch(self, request, pk):
        setting = get_object_or_404(Settings, pk=pk)
        serializer = SettingsSerializer(setting, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    def delete(self, request, pk):
        setting = get_object_or_404(Settings, pk=pk)
        setting.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)