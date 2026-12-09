
from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.auth.views import PasswordChangeView
from django.contrib.auth.forms import PasswordChangeForm
from django.views.generic import UpdateView
from django.urls import reverse_lazy
from django.utils.http import url_has_allowed_host_and_scheme

from .models import Usuario
from .forms import PerfilForm


# Realiza o login do usuário.
def login_view(request):
    next_url = request.POST.get('next') or request.GET.get('next', '')

    if request.method == 'POST':
        identificador = request.POST.get('identificador')
        senha = request.POST.get('senha')

        usuario = authenticate(
            request,
            username=identificador,
            password=senha
        )

        if usuario is not None:
            login(request, usuario)
            messages.success(request, 'Login realizado com sucesso!')

            if next_url and url_has_allowed_host_and_scheme(
                next_url,
                allowed_hosts={request.get_host()},
            ):
                return redirect(next_url)

            return redirect('autenticacao:painel')

        messages.error(request, 'Usuário ou senha inválidos.')

    return render(
        request,
        'autenticacao/login.html',
        {'next_url': next_url}
    )


def cadastro_view(request):
    # Apenas interface: a criação de usuário será implementada em outra issue.
    messages.info(request, "Funcionalidade de cadastro em desenvolvimento!")
    return render(request, 'autenticacao/cadastro.html')


def logout_view(request):
    logout(request)
    messages.success(request, 'Você saiu da sua conta.')
    return redirect('core:home')


def painel(request):
    # Dados fixos, apenas para a interface.
    cursos = [
        {
            "titulo": "Python do Zero",
            "professor": "Ana Souza",
            "progresso": 72,
            "aulas_concluidas": 18,
            "aulas_total": 25,
        },
        {
            "titulo": "Django na Prática",
            "professor": "Carlos Lima",
            "progresso": 40,
            "aulas_concluidas": 10,
            "aulas_total": 25,
        },
        {
            "titulo": "HTML e CSS Moderno",
            "professor": "Marina Alves",
            "progresso": 100,
            "aulas_concluidas": 20,
            "aulas_total": 20,
        },
    ]

    context = {
        "usuario": {
            "nome": nome,
        },
        "cursos": cursos,
        "resumo": [
            {
                "rotulo": "Cursos",
                "valor": len(cursos),
                "descricao": "matrículas ativas.",
            },
            {
                "rotulo": "Aulas concluídas",
                "valor": sum(c["aulas_concluidas"] for c in cursos),
                "descricao": "somando todos os cursos.",
            },
            {
                "rotulo": "Progresso médio",
                "valor": f"{sum(c['progresso'] for c in cursos) // len(cursos)}%",
                "descricao": "média entre os cursos.",
            },
        ],
    }

    return render(request, "autenticacao/painel.html", context)


class PerfilUpdateView(LoginRequiredMixin, UpdateView):
    model = Usuario
    form_class = PerfilForm
    template_name = 'autenticacao/perfil.html'
    success_url = reverse_lazy('autenticacao:perfil')

    def get_object(self, queryset=None):
        return self.request.user

    def form_valid(self, form):
        messages.success(self.request, 'Perfil atualizado com sucesso!')
        return super().form_valid(form)


class AlterarSenhaView(LoginRequiredMixin, PasswordChangeView):
    form_class = PasswordChangeForm
    template_name = 'autenticacao/alterar_senha.html'
    success_url = reverse_lazy('autenticacao:perfil')

    def form_valid(self, form):
        messages.success(self.request, 'Senha alterada com sucesso!')
        return super().form_valid(form)
