from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import PasswordChangeForm
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.auth.views import PasswordChangeView
from django.shortcuts import redirect, render
from django.urls import reverse_lazy
from django.utils.http import url_has_allowed_host_and_scheme
from django.views.generic import UpdateView

from cursos.models import Curso

from .forms import CadastroForm, PerfilForm
from .models import Usuario


def login_view(request):
    next_url = request.POST.get("next") or request.GET.get("next", "")

    if request.method == "POST":
        identificador = (request.POST.get("identificador") or "").strip()
        senha = request.POST.get("senha")
        usuario = None
        if identificador and senha:
            usuario = authenticate(
                request,
                matricula=identificador,
                password=senha,
            )
            if usuario is None:
                usuario = authenticate(
                    request,
                    username=identificador,
                    password=senha,
                )
            if usuario is None:
                nomes_de_usuario = list(
                    Usuario.objects.filter(email__iexact=identificador)
                    .values_list("username", flat=True)[:2]
                )
                if len(nomes_de_usuario) == 1:
                    usuario = authenticate(
                        request,
                        username=nomes_de_usuario[0],
                        password=senha,
                    )

        if usuario is not None:
            login(request, usuario)
            messages.success(request, "Login realizado com sucesso!")

            if next_url and url_has_allowed_host_and_scheme(
                next_url,
                allowed_hosts={request.get_host()},
                require_https=request.is_secure(),
            ):
                return redirect(next_url)

            return redirect("core:home")

        messages.error(request, "Identificador ou senha inválidos.")

    return render(
        request,
        "autenticacao/login.html",
        {"next_url": next_url},
    )


def cadastro_view(request):
    form = CadastroForm(request.POST if request.method == "POST" else None)
    if request.method == "POST" and form.is_valid():
        usuario = form.save()
        login(
            request,
            usuario,
            backend="autenticacao.backends.MatriculaBackend",
        )
        messages.success(
            request,
            "Cadastro realizado! Sua matrícula institucional é "
            f"{usuario.matricula_institucional}.",
        )
        return redirect("core:home")

    return render(request, "autenticacao/cadastro.html", {"form": form})


def logout_view(request):
    logout(request)
    messages.success(request, "Você saiu da sua conta.")
    return redirect("core:home")


@login_required
def painel(request):
    eh_professor = request.user.papel == Usuario.Papel.PROFESSOR
    if eh_professor:
        cursos = Curso.objects.filter(professor=request.user)
        descricao_cursos = "cursos sob sua responsabilidade."
    else:
        cursos = Curso.objects.filter(matriculas__aluno=request.user)
        descricao_cursos = "cursos com matrícula ativa."

    cursos = cursos.order_by("titulo")
    total_cursos = cursos.count()
    context = {
        "usuario": {
            "nome": request.user.get_full_name() or request.user.get_username(),
        },
        "eh_professor": eh_professor,
        "cursos": cursos,
        "resumo": [
            {
                "rotulo": "Cursos",
                "valor": total_cursos,
                "descricao": descricao_cursos,
            },
            {
                "rotulo": "Aulas concluídas",
                "valor": "—",
                "descricao": "acompanhamento de progresso indisponível.",
            },
            {
                "rotulo": "Progresso médio",
                "valor": "—",
                "descricao": "acompanhamento de progresso indisponível.",
            },
        ],
    }

    return render(request, "autenticacao/painel.html", context)


class PerfilUpdateView(LoginRequiredMixin, UpdateView):
    model = Usuario
    form_class = PerfilForm
    template_name = "autenticacao/perfil.html"
    success_url = reverse_lazy("autenticacao:perfil")

    def get_object(self, queryset=None):
        return self.request.user

    def form_valid(self, form):
        messages.success(self.request, "Perfil atualizado com sucesso!")
        return super().form_valid(form)


class AlterarSenhaView(LoginRequiredMixin, PasswordChangeView):
    form_class = PasswordChangeForm
    template_name = "autenticacao/alterar_senha.html"
    success_url = reverse_lazy("autenticacao:perfil")

    def form_valid(self, form):
        messages.success(self.request, "Senha alterada com sucesso!")
        return super().form_valid(form)
