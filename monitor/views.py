from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import BasePermission
from .models import Process
from .serializers import ProcessSerializer
from django.utils import timezone
from django.shortcuts import render

class IsApiKeyAuthenticated(BasePermission):
    def has_permission(self, request, view):
        api_key = request.headers.get('Authorization', '').replace('Bearer ', '')
        return api_key == 'x7k9p3m2n5q8r4t6'  # In production, store this securely

class ProcessDataView(APIView):
    permission_classes = [IsApiKeyAuthenticated]

    def post(self, request):
        serializer = ProcessSerializer(data=request.data, many=True)
        if serializer.is_valid():
            serializer.save()
            return Response({"status": "success"}, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def get(self, request):
        hostname = request.query_params.get('hostname')
        if hostname:
            processes = Process.objects.filter(hostname=hostname).order_by('-timestamp')[:1000]
        else:
            processes = Process.objects.all().order_by('-timestamp')[:1000]
        serializer = ProcessSerializer(processes, many=True)
        return Response(serializer.data)
    

def process_monitor_view(request):
    return render(request, 'index.html')