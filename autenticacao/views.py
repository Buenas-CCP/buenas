from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.auth.views import PasswordChangeView
from django.contrib.auth.forms import PasswordChangeForm
from django.views.generic import UpdateView
from django.urls import reverse_lazy
from django.utils.http import url_has_allowed_host_and_scheme

from core.models import Matricula
from cursos.models import Curso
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


@login_required
def painel(request):
    usuario = request.user

    nome = usuario.get_full_name() or usuario.username

    if usuario.papel == Usuario.Papel.ALUNO:
        cursos = Curso.objects.filter(
            matriculas__aluno=usuario
        ).select_related(
            "professor"
        )

        resumo = [
            {
                "rotulo": "Cursos",
                "valor": cursos.count(),
                "descricao": "cursos em que você está matriculado.",
            }
        ]

        eh_professor = False

    else:
        cursos = Curso.objects.filter(
            professor=usuario
        ).select_related(
            "professor"
        ).prefetch_related(
            "modulos__aulas"
        )

        resumo = [
            {
                "rotulo": "Cursos",
                "valor": cursos.count(),
                "descricao": "cursos sob sua responsabilidade.",
            }
        ]

        eh_professor = True

    context = {
        "usuario": {
            "nome": nome,
        },
        "cursos": cursos,
        "resumo": resumo,
        "eh_professor": eh_professor,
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
