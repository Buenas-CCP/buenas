from django.db.models import Count
from django.shortcuts import render

from autenticacao.models import Usuario
from cursos.models import Curso, Materia

from .models import Matricula


def home(request):
    """Home que muda conforme quem está acessando.

    - Deslogado: vitrine com chamada para cadastro/login.
    - Professor: seus cursos e matérias.
    - Aluno: cursos em que está matriculado e sugestões.
    """
    user = request.user

    if not user.is_authenticated:
        return _home_visitante(request)
    if user.papel == Usuario.Papel.PROFESSOR:
        return _home_professor(request)
    return _home_aluno(request)


def _home_visitante(request):
    cursos = Curso.objects.select_related("professor")[:3]
    return render(request, "core/home.html", {"cursos": cursos})


def _home_professor(request):
    user = request.user
    cursos = (
        Curso.objects.filter(professor=user)
        .annotate(total_alunos=Count("matriculas", distinct=True))
        .order_by("titulo")
    )
    materias = (
        Materia.objects.filter(professor=user)
        .select_related("modulo__curso")
        .annotate(total_aulas=Count("aulas"))
        .order_by("modulo__curso__titulo", "modulo__ordem", "ordem")
    )
    return render(
        request,
        "core/home_professor.html",
        {
            "nome": user.get_full_name() or user.get_username(),
            "cursos": cursos,
            "materias": materias,
        },
    )


def _home_aluno(request):
    user = request.user
    matriculas = (
        Matricula.objects.filter(aluno=user)
        .select_related("curso__professor")
        .order_by("curso__titulo")
    )
    ids_cursos = [m.curso_id for m in matriculas]
    materias = (
        Materia.objects.filter(modulo__curso_id__in=ids_cursos)
        .select_related("modulo__curso")
        .annotate(total_aulas=Count("aulas"))
        .order_by("modulo__curso__titulo", "modulo__ordem", "ordem")
    )
    sugestoes = Curso.objects.exclude(pk__in=ids_cursos).select_related("professor")[:3]
    return render(
        request,
        "core/home_aluno.html",
        {
            "nome": user.get_full_name() or user.get_username(),
            "matriculas": matriculas,
            "materias": materias,
            "sugestoes": sugestoes,
        },
    )
