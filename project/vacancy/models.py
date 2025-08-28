from django.db import models
from django.db.models import CASCADE


# Create your models here.

class Sort(models.Model):
    title = models.CharField(max_length=50, unique=True, verbose_name="nomi")

    def __str__(self):
        return f"{self.title}"

    class Meta:
        verbose_name = "ish turi"
        verbose_name_plural = "Ish Turlari"

class Vacancy(models.Model):
    name = models.CharField(max_length=100, verbose_name="Ish nomi")
    sort = models.ForeignKey(Sort, on_delete=CASCADE, verbose_name="ish nomi")
    description = models.TextField(null=True, blank=True, verbose_name="ish haqida")
    image = models.ImageField(upload_to="images/", null=True, blank=True, verbose_name="rasmi")
    age_range = models.CharField(null=True, blank=True, verbose_name="yosh oralig'i")
    salary = models.CharField(null=True, blank=True, verbose_name="ish haqi")
    created = models.DateTimeField(auto_now_add=True, verbose_name="qoshilgan vaqti")
    published = models.BooleanField(default=True, verbose_name="saytga chiqarish")

    def __str__(self):
        return f"{self.name}"

    class Meta:
        verbose_name = "Elon"
        verbose_name_plural = "Elonlar"

