import uuid
from django.db import models
from django.utils import timezone


class PurchaseInquiry(models.Model):
    REQUEST_TYPE_CHOICES = [
        ("purchase", "درخواست خرید"),
        ("consultation", "درخواست مشاوره"),
    ]
    BUSINESS_TYPE_CHOICES = [
        ("restaurant", "رستوران"),
        ("cafe_restaurant", "کافه رستوران"),
        ("hotel", "هتل"),
        ("other", "سایر"),
    ]
    INTEGRATION_MODE_CHOICES = [
        ("api", "اتصال API به سیستم فعلی"),
        ("panel", "پنل اختصاصی ENJINEX"),
    ]
    STATUS_CHOICES = [
        ("new", "جدید"),
        ("contacted", "تماس گرفته شده"),
        ("qualified", "تأیید شده"),
        ("rejected", "رد شده"),
    ]

    tracking_code = models.CharField(
        max_length=20, unique=True, blank=True, verbose_name="کد پیگیری"
    )

    request_type = models.CharField(
        max_length=20, choices=REQUEST_TYPE_CHOICES, verbose_name="نوع درخواست"
    )
    restaurant_name = models.CharField(max_length=200, verbose_name="نام رستوران / مجموعه")
    contact_first_name = models.CharField(max_length=100, verbose_name="نام مسئول")
    contact_last_name = models.CharField(max_length=100, verbose_name="نام خانوادگی مسئول")
    phone = models.CharField(max_length=30, verbose_name="شماره تماس")
    email = models.EmailField(blank=True, null=True, verbose_name="ایمیل")
    city = models.CharField(max_length=100, verbose_name="شهر")
    business_type = models.CharField(
        max_length=30, choices=BUSINESS_TYPE_CHOICES, verbose_name="نوع کسب‌وکار"
    )
    address = models.TextField(verbose_name="آدرس مجموعه")
    integration_mode = models.CharField(
        max_length=20, choices=INTEGRATION_MODE_CHOICES, verbose_name="روش اتصال"
    )
    installation_environment = models.TextField(
        blank=True, verbose_name="محیط نصب"
    )
    notes = models.TextField(blank=True, verbose_name="توضیحات")
    status = models.CharField(
        max_length=20, choices=STATUS_CHOICES, default="new", verbose_name="وضعیت"
    )
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="تاریخ ایجاد")

    class Meta:
        verbose_name = "درخواست خرید"
        verbose_name_plural = "درخواست‌های خرید"
        ordering = ["-created_at"]

    def save(self, *args, **kwargs):
        if not self.tracking_code:
            year = timezone.now().year
            self.tracking_code = f"ENJ-{year}-{uuid.uuid4().hex[:8].upper()}"
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.tracking_code} - {self.restaurant_name}"


class ContactMessage(models.Model):
    name = models.CharField(max_length=150, verbose_name="نام")
    email = models.EmailField(verbose_name="ایمیل")
    phone = models.CharField(max_length=30, blank=True, verbose_name="شماره تماس")
    subject = models.CharField(max_length=200, blank=True, verbose_name="موضوع")
    message = models.TextField(verbose_name="پیام")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="تاریخ ارسال")

    class Meta:
        verbose_name = "پیام تماس"
        verbose_name_plural = "پیام‌های تماس"
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.name} - {self.subject}"