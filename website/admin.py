from django.contrib import admin
from .models import Faq, Slider


@admin.register(Faq)
class FaqAdmin(admin.ModelAdmin):
    list_display = ["question", "order", "is_active"]
    list_filter = ["is_active"]
    search_fields = ["question", "answer"]


@admin.register(Slider)
class SliderAdmin(admin.ModelAdmin):
    list_display = ["title", "order", "is_active"]
    list_filter = ["is_active"]
