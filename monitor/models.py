from django.db import models

class Process(models.Model):
    pid = models.IntegerField()
    name = models.CharField(max_length=255)
    cpu_percent = models.FloatField()
    memory_mb = models.FloatField()
    parent_pid = models.IntegerField()
    hostname = models.CharField(max_length=255)
    timestamp = models.DateTimeField()
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        indexes = [
            models.Index(fields=['hostname', 'timestamp']),
        ]

    def __str__(self):
        return f"{self.name} ({self.pid}) - {self.hostname}"