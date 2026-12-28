from django.db import models


class Product(models.Model):
    name = models.CharField(max_length=200, verbose_name="نام محصول")
    slug = models.SlugField(max_length=200, unique=True, verbose_name="اسلاگ")
    description = models.TextField(verbose_name="توضیح کوتاه")
    long_description = models.TextField(verbose_name="توضیحات کامل")
    feature_highlights = models.TextField(
        blank=True, verbose_name="ویژگی‌های برجسته"
    )
    category = models.CharField(
        max_length=100, blank=True, verbose_name="دسته‌بندی"
    )
    sku = models.CharField(max_length=50, unique=True, verbose_name="SKU")
    image = models.ImageField(
        upload_to="products/", blank=True, null=True, verbose_name="عکس محصول"
    )
    thumbnail = models.ImageField(
        upload_to="products/thumbnails/",
        blank=True,
        null=True,
        verbose_name="عونکیت محصول",
    )
    price = models.DecimalField(
        max_digits=10, decimal_places=2, blank=True, null=True, verbose_name="قیمت"
    )
    status = models.CharField(
        max_length=20,
        default="active",
        verbose_name="وضعیت",
    )
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="تاریخ ایجاد")

    class Meta:
        verbose_name = "محصول"
        verbose_name_plural = "محصولات"
        ordering = ["-created_at"]

    def __str__(self):
        return self.name


class ProductImage(models.Model):
    product = models.ForeignKey(
        Product, on_delete=models.CASCADE, related_name="images"
    )
    image = models.ImageField(upload_to="products/gallery/")
    alt_text = models.CharField(max_length=200, blank=True, null=True)
    order = models.IntegerField(default=0, verbose_name="ترتیب")

    class Meta:
        verbose_name = "عکس محصول"
        verbose_name_plural = "عوضاً محصولات"
        ordering = ["order", "id"]

    def __str__(self):
        return f"{self.product.name} - عکس {self.id}"