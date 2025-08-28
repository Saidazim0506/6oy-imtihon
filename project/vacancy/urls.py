from tkinter.font import names

from django.urls import path
from .views import index, vacancy_by_sort, vacancy_detail, add_vacancy

urlpatterns = [
    path('', index, name="index"),
    path('vacancy/add/', add_vacancy, name="add_vacancy"),
    path('sort/<int:sort_id>/', vacancy_by_sort, name="vacancy_by_sort"),
    path('news/<int:pk>/', vacancy_detail, name="vacancy_detail"),
]