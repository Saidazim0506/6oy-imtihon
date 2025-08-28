from django.shortcuts import render, get_object_or_404, redirect
from .models import Sort, Vacancy
from .form import VacancyForm
from django.http import HttpRequest

# Create your views here.

def index(request):
    sorts = Sort.objects.all()
    vacancies = Vacancy.objects.all()

    context = {
        "sorts": sorts,
        "vacancies": vacancies
    }

    return render(request, "vacancy/index.html", context)


def vacancy_by_sort(request, sort_id: int):
    sorts = Sort.objects.all()
    sort = get_object_or_404(Sort, pk=sort_id)
    vacancies = Vacancy.objects.filter(sort=sort, published=True)
    context = {
        "sorts": sorts,
        "vacancies": vacancies,
    }
    return render(request, "vacancy/index.html", context)


def vacancy_detail(request, pk: int):
    sorts = Sort.objects.all()
    vacancy = get_object_or_404(Vacancy, pk=pk, published=True)

    context = {
        "sorts": sorts,
        "vacancy": vacancy
    }
    return render(request, "vacancy/detail.html", context)



def add_vacancy(request: HttpRequest):
    if request.user.is_staff:
        if request.method == "POST":
            form = VacancyForm(data=request.POST, files=request.FILES)
            if form.is_valid():
                vacancy = form.save()
                return redirect("vacancy_detail", vacancy.pk)

        else:
            form = VacancyForm()

    context = {
        "form": form,
        "title": "Elon qo'shish"
    }
    return render(request, "vacancy/add_vacancy.html", context)