
from django.shortcuts import get_object_or_404, render, redirect
from django.contrib import messages
from django.contrib.auth.views import redirect_to_login
from django.urls import reverse
from django.views.decorators.http import require_POST

from autenticacao.models import Usuario
from core.models import Matricula
from .models import Curso


# Lista os cursos disponíveis.
def cursos_view(request):
    eh_professor = (
        request.user.is_authenticated
        and request.user.papel == Usuario.Papel.PROFESSOR
    )

    return render(
        request=request,
        template_name='cursos/cursos_list.html',
        context={
            'cursos': Curso.objects.select_related("professor"),
            'eh_professor': eh_professor,
        }
    )


# Exibe os detalhes do curso e verifica as permissões do usuário.
def curso_detail_view(request, curso_id):
    curso = get_object_or_404(
        Curso.objects.select_related("professor").prefetch_related(
            "modulos__aulas"
        ),
        id=curso_id,
    )

    matriculado = False
    professor_dono = False

    if request.user.is_authenticated:
        if request.user.papel == Usuario.Papel.ALUNO:
            matriculado = Matricula.objects.filter(
                aluno=request.user,
                curso=curso,
            ).exists()

        elif request.user.papel == Usuario.Papel.PROFESSOR:
            professor_dono = curso.professor_id == request.user.id

    return render(
        request=request,
        template_name='cursos/detalhe_curso.html',
        context={
            'curso': curso,
            'matriculado': matriculado,
            'professor_dono': professor_dono,
        }
    )


# Realiza a matrícula de um aluno em um curso.
@require_POST
def matricular_curso_view(request, curso_id):
    curso = get_object_or_404(Curso, id=curso_id)

    url_curso = reverse('cursos:curso_detail', args=[curso.id])

    if not request.user.is_authenticated:
        return redirect_to_login(
            url_curso,
            login_url=reverse('autenticacao:login')
        )

    if request.user.papel != Usuario.Papel.ALUNO:
        messages.error(request, 'Apenas alunos podem se matricular.')
        return redirect(url_curso)

    matricula, criada = Matricula.objects.get_or_create(
        aluno=request.user,
        curso=curso,
    )

    if criada:
        messages.success(request, 'Matrícula realizada com sucesso!')
    else:
        messages.info(request, 'Você já está matriculado neste curso.')

    return redirect(url_curso)
