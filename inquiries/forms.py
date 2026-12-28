from django import forms
from .models import PurchaseInquiry, ContactMessage


class PurchaseInquiryForm(forms.ModelForm):
    class Meta:
        model = PurchaseInquiry
        fields = [
            "request_type",
            "restaurant_name",
            "contact_first_name",
            "contact_last_name",
            "phone",
            "email",
            "city",
            "business_type",
            "address",
            "integration_mode",
            "installation_environment",
            "notes",
        ]
        widgets = {
            "request_type": forms.RadioSelect(),
            "restaurant_name": forms.TextInput(attrs={"placeholder": "نام رستوران / مجموعه"}),
            "contact_first_name": forms.TextInput(attrs={"placeholder": "نام"}),
            "contact_last_name": forms.TextInput(attrs={"placeholder": "نام خانوادگی"}),
            "phone": forms.TextInput(attrs={"placeholder": "۰۹xxxxxxxxx"}),
            "email": forms.EmailInput(attrs={"placeholder": "example@email.com"}),
            "city": forms.TextInput(attrs={"placeholder": "شهر"}),
            "business_type": forms.Select(),
            "address": forms.Textarea(attrs={"rows": 3, "placeholder": "آدرس کامل مجموعه"}),
            "integration_mode": forms.RadioSelect(),
            "installation_environment": forms.Textarea(
                attrs={"rows": 3, "placeholder": "توضیح محیط نصب"}
            ),
            "notes": forms.Textarea(attrs={"rows": 3, "placeholder": "توضیحات اضافی"}),
        }
        labels = {
            "request_type": "نوع درخواست",
            "restaurant_name": "نام رستوران / مجموعه",
            "contact_first_name": "نام مسئول",
            "contact_last_name": "نام خانوادگی مسئول",
            "phone": "شماره تماس",
            "email": "ایمیل (اختیاری)",
            "city": "شهر",
            "business_type": "نوع کسب‌وکار",
            "address": "آدرس مجموعه",
            "integration_mode": "روش اتصال",
            "installation_environment": "محیط نصب",
            "notes": "توضیحات",
        }

    def clean_phone(self):
        phone = self.cleaned_data.get("phone", "")
        if not phone:
            raise forms.ValidationError("شماره تماس الزامی است.")
        if not phone.isdigit() or len(phone) < 10:
            raise forms.ValidationError("شماره تماس معتبر نیست.")
        return phone


class ContactMessageForm(forms.ModelForm):
    class Meta:
        model = ContactMessage
        fields = ["name", "email", "phone", "subject", "message"]
        widgets = {
            "name": forms.TextInput(attrs={"placeholder": "نام شما"}),
            "email": forms.EmailInput(attrs={"placeholder": "example@email.com"}),
            "phone": forms.TextInput(attrs={"placeholder": "۰۹xxxxxxxxx"}),
            "subject": forms.TextInput(attrs={"placeholder": "موضوع"}),
            "message": forms.Textarea(attrs={"rows": 5, "placeholder": "پیام شما"}),
        }
        labels = {
            "name": "نام",
            "email": "ایمیل",
            "phone": "شماره تماس",
            "subject": "موضوع",
            "message": "پیام",
        }