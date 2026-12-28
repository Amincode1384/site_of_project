from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.http import JsonResponse, HttpResponse
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_http_methods
from django.contrib.auth.decorators import login_required
from django.db import transaction
from .models import Faq, Slider


def home(request):
    """Home page - Hero section with all 13 sections"""
    return render(request, "website/home.html")


def about(request):
    """About / product introduction section"""
    return render(request, "website/about.html")


def features(request):
    """Key features section"""
    return render(request, "website/features.html")


def how_it_works(request):
    """How it works section"""
    return render(request, "website/how_it_works.html")


def software_integration(request):
    """Software & integration section"""
    return render(request, "website/software_integration.html")


def specifications(request):
    """Technical specifications section"""
    return render(request, "website/specifications.html")


def gallery(request):
    """Product gallery section"""
    return render(request, "website/gallery.html")


def purchase(request):
    """Multi-step purchase inquiry form"""
    from inquiries.forms import PurchaseInquiryForm

    if request.method == "POST":
        form = PurchaseInquiryForm(request.POST)
        if form.is_valid():
            inquiry = form.save(commit=False)
            inquiry.save()
            tracking_code = inquiry.tracking_code
            messages.success(request, f"درخواست ثبت شد. کد پیگیری: {tracking_code}")
            return redirect("website:thanks", tracking_code=tracking_code)
    else:
        form = PurchaseInquiryForm()

    return render(request, "website/purchase.html", {"form": form})


def faq(request):
    """FAQ section"""
    faqs = Faq.objects.filter(is_active=True).order_by("order")
    return render(request, "website/faq.html", {"faqs": faqs})


def contact(request):
    """Contact section"""
    from inquiries.forms import ContactMessageForm

    if request.method == "POST":
        form = ContactMessageForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "پیام شما ارسال شد. ما به زودی با شما تماس می‌گیریم.")
            return redirect("website:contact")
    else:
        form = ContactMessageForm()

    return render(request, "website/contact.html", {"form": form})


def thanks(request, tracking_code):
    """Thanks page with tracking code"""
    return render(request, "website/thanks.html", {"tracking_code": tracking_code})
