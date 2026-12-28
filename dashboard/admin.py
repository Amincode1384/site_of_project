from django.contrib import admin
from .models import SystemLog, ApiUsageLog


@admin.register(SystemLog)
class SystemLogAdmin(admin.ModelAdmin):
    list_display = ["level", "message", "module", "timestamp"]
    list_filter = ["level", "timestamp"]
    search_fields = ["message", "module"]


@admin.register(ApiUsageLog)
class ApiUsageLogAdmin(admin.ModelAdmin):
    list_display = ["endpoint", "method", "status_code", "timestamp"]
    list_filter = ["status_code", "method", "timestamp"]
    search_fields = ["endpoint", "error_message"]
