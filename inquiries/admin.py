from django.contrib import admin
from .models import PurchaseInquiry, ContactMessage


@admin.register(PurchaseInquiry)
class PurchaseInquiryAdmin(admin.ModelAdmin):
    list_display = ["tracking_code", "restaurant_name", "business_type", "integration_mode", "status", "created_at"]
    list_filter = ["status", "business_type", "integration_mode", "request_type"]
    search_fields = ["tracking_code", "restaurant_name", "contact_first_name", "contact_last_name", "phone", "city"]
    readonly_fields = ["tracking_code", "created_at"]


@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ["name", "email", "subject", "created_at"]
    search_fields = ["name", "email", "subject", "message"]
