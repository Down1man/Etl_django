from django.contrib import admin
from .models import ETLRun

@admin.register(ETLRun)
class ETLRunAdmin(admin.ModelAdmin):
    list_display = ('started','finished','status')
