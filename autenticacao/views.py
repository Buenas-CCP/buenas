from django.conf import settings
from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.shortcuts import redirect, render
from django.urls import reverse
from django.utils.http import url_has_allowed_host_and_scheme

# Create your views here.


def login_view(request):
    if request.method == "GET":
        return render(request, 'autenticacao/login.html')

    identificador = request.POST.get('identificador')
    senha = request.POST.get('senha')

    usuario = authenticate(
        request,
        matricula=identificador,
        password = senha,
    )

    if usuario is not None:
        login(request, usuario)

        next = request.POST.get('next') or request.GET.get('next')

        if next and url_has_allowed_host_and_scheme(
            next,
            allowed_hosts={request.get_host()},
            require_https=request.is_secure(),
        ):
            return redirect(next)
        if usuario.papel == "professor":
            return redirect(reverse("cursos:minhas_materias"))
        return redirect(reverse("cursos:cursos_list"))

    messages.error(request, "Matrícula ou senha inválidas.")
    return render(request, 'autenticacao/login.html')

def logout_view(request):
    logout(request)
    return redirect(settings.LOGOUT_REDIRECT_URL)



def cadastro_view(request):
    # Apenas interface: a criação de usuário será implementada em outra issue.
    return render(request, 'autenticacao/cadastro.html')

@login_required
def painel(request):
    # Dados fixos, apenas para a interface.
    cursos = [
        {"titulo": "Python do Zero", "professor": "Ana Souza",
        "progresso": 72, "aulas_concluidas": 18, "aulas_total": 25},
        {"titulo": "Django na Prática", "professor": "Carlos Lima",
        "progresso": 40, "aulas_concluidas": 10, "aulas_total": 25},
        {"titulo": "HTML e CSS Moderno", "professor": "Marina Alves",
        "progresso": 100, "aulas_concluidas": 20, "aulas_total": 20},
    ]

    context = {
        "usuario": {"nome": "Maria Silva"},
        "cursos": cursos,
        "resumo": [
            {"rotulo": "Cursos", "valor": len(cursos),
            "descricao": "matrículas ativas."},
            {"rotulo": "Aulas concluídas",
            "valor": sum(c["aulas_concluidas"] for c in cursos),
            "descricao": "somando todos os cursos."},
            {"rotulo": "Progresso médio",
             "valor": f"{sum(c['progresso'] for c in cursos) // len(cursos)}%",
            "descricao": "média entre os cursos."},
        ],
    }
    return render(request, "autenticacao/painel.html", context)
