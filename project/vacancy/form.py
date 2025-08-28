from django import forms
from .models import Sort, Vacancy

class VacancyForm(forms.ModelForm):
    class Meta:
        model = Vacancy
        fields = ['name', 'description', 'image', 'age_range', 'salary', 'sort', 'published']
        exclude = ['views']
        labels = {"name": "Elon ismi"}
        widgets = {
            'title': forms.TextInput(attrs={
                "style": "width: 300px; background-color: red; border-radius: 20px; padding: 10px;"
            }),
        }