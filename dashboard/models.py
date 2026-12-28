from django.db import models


class SystemLog(models.Model):
    LEVEL_CHOICES = [
        ("info", "Info"),
        ("warning", "Warning"),
        ("error", "Error"),
    ]
    level = models.CharField(max_length=10, choices=LEVEL_CHOICES, default="info")
    message = models.TextField()
    module = models.CharField(max_length=100, blank=True)
    timestamp = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "سیستم لاگ"
        verbose_name_plural = "سیستم لاگ‌ها"
        ordering = ["-timestamp"]

    def __str__(self):
        return f"[{self.level}] {self.message[:50]}"


class ApiUsageLog(models.Model):
    endpoint = models.CharField(max_length=200)
    method = models.CharField(max_length=10)
    status_code = models.IntegerField()
    request_data = models.TextField(blank=True)
    response_data = models.TextField(blank=True)
    error_message = models.TextField(blank=True)
    timestamp = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "API لاگ"
        verbose_name_plural = "API لاگ‌ها"
        ordering = ["-timestamp"]

    def __str__(self):
        return f"{self.method} {self.endpoint} - {self.status_code}"
