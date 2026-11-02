from django.shortcuts import render
from cursos.models import Curso

# Create your views here.

def home(request):
    cursos = Curso.objects.order_by('-id')[:3]

    return render(request, 'core/home.html', {
        'cursos': cursos
    })
