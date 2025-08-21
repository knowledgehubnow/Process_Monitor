from rest_framework import serializers
from .models import Process

class ProcessSerializer(serializers.ModelSerializer):
    class Meta:
        model = Process
        fields = ['pid', 'name', 'cpu_percent', 'memory_mb', 'parent_pid', 'hostname', 'timestamp']