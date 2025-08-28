from django.contrib import admin
from django.utils.safestring import mark_safe
from .models import Sort, Vacancy

# Register your models here.
admin.site.register(Sort)

@admin.register(Vacancy)
class VacancyAdmin(admin.ModelAdmin):
    list_display = ("pk", "name", "sort", "short_description", "age_range", "salary", "created", "get_image")
    list_display_links = ("pk", "name",)
    list_editable = ("age_range", "sort", "salary")
    search_fields = ("sort", "description")
    list_filter = ("created",)

    def short_description(self, obj):
        return obj.description[:50]  # 50 belgi

    short_description.short_description = "Ish haqida"

    def get_image(self, obj: Vacancy):
        if obj.image:
            return mark_safe(f'<img src="{obj.image.url}" width="60px">')
        return '-'