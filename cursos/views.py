from django.shortcuts import get_object_or_404, render

from .models import Curso


# Create your views here.
def cursos_view(request):
    return render(
        request=request,
        template_name='cursos/cursos_list.html',
        context={'cursos': Curso.objects.select_related("professor")}
    )

def curso_detail_view(request, curso_id):
    curso = get_object_or_404(
        Curso.objects.prefetch_related("modulos__aulas"),
        id=curso_id,
    )

    return render(
        request=request,
        template_name='cursos/detalhe_curso.html',
        context={'curso': curso}
    )