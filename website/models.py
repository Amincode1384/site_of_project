from django.db import models


class Faq(models.Model):
    question = models.CharField(max_length=300, verbose_name="پرسش")
    answer = models.TextField(verbose_name="پاسخ")
    order = models.IntegerField(default=0, verbose_name="ترتیب")
    is_active = models.BooleanField(default=True, verbose_name="فعال")

    class Meta:
        verbose_name = "پرسش متداول"
        verbose_name_plural = "پرسش‌های متداول"
        ordering = ["order", "id"]

    def __str__(self):
        return self.question


class Slider(models.Model):
    title = models.CharField(max_length=200, verbose_name="عنوان")
    subtitle = models.CharField(max_length=300, blank=True, verbose_name="زیرعنوان")
    image = models.ImageField(upload_to="sliders/", verbose_name="تصویر")
    order = models.IntegerField(default=0, verbose_name="ترتیب")
    is_active = models.BooleanField(default=True, verbose_name="فعال")

    class Meta:
        verbose_name = "اسلایدر"
        verbose_name_plural = "اسلایدرها"
        ordering = ["order", "id"]

    def __str__(self):
        return self.title