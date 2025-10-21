from django.db import models

class ETLRun(models.Model):
    started = models.DateTimeField(auto_now_add=True)
    finished = models.DateTimeField(null=True, blank=True)
    status = models.CharField(max_length=32, default='pending')
    note = models.TextField(blank=True, null=True)
