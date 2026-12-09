from django.db.models import Count
from django.contrib import messages
from django.contrib.auth.views import redirect_to_login
from django.core.exceptions import PermissionDenied
from django.shortcuts import get_object_or_404, redirect
from django.urls import reverse
from django.views.decorators.http import require_POST
from django.views.generic import (
    CreateView,
    DeleteView,
    DetailView,
    ListView,
    UpdateView,
)

from autenticacao.mixins import (
    AlunoRequiredMixin,
    ProfessorDaAulaMixin,
    ProfessorDaMateriaMixin,
    ProfessorDonoDoCursoMixin,
    ProfessorDoMaterialMixin,
    ProfessorRequiredMixin,
)
from core.models import Matricula

from .forms import AulaForm, CursoForm, MaterialForm, ModuloForm
from .models import Curso, Materia, Modulo


# ---------------------------------------------------------------------------
# Públicas: catálogo de cursos
# ---------------------------------------------------------------------------
class ListCursosView(ListView):
    model = Curso
    template_name = "cursos/cursos_list.html"
    context_object_name = "cursos"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["eh_professor"] = (
            self.request.user.is_authenticated
            and self.request.user.papel == "professor"
        )
        return context


class DetailCursosView(DetailView):
    model = Curso
    template_name = "cursos/detalhe_curso.html"
    context_object_name = "curso"
    queryset = Curso.objects.prefetch_related("modulos__materias__professor")

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        user = self.request.user
        context["matriculado"] = (
            user.is_authenticated
            and user.papel == "aluno"
            and Matricula.objects.filter(aluno=user, curso=self.object).exists()
        )
        return context


class CursoFormPageMixin:
    titulo = ""
    descricao_form = ""

    def form_valid(self, form):
        form.instance.professor = self.request.user
        return super().form_valid(form)

    def get_success_url(self):
        return reverse("cursos:curso_detail", args=[self.object.pk])

    def get_context_data(self, **kwargs):
        contexto = super().get_context_data(**kwargs)
        curso = getattr(self, "curso", None)
        contexto.update(
            titulo=self.titulo,
            titulo_sessao=curso.titulo if curso else "Novo curso",
            descricao=self.descricao_form,
            url_voltar=reverse("cursos:cursos_list"),
            url_excluir=(
                reverse("cursos:curso_excluir", args=[curso.pk])
                if curso and getattr(self, "object", None)
                else None
            ),
        )
        return contexto


class CursoCreateView(ProfessorRequiredMixin, CursoFormPageMixin, CreateView):
    model = Curso
    form_class = CursoForm
    template_name = "crud/form.html"
    titulo = "Novo curso"
    descricao_form = "Preencha os dados para cadastrar o curso."


class CursoUpdateView(ProfessorDonoDoCursoMixin, CursoFormPageMixin, UpdateView):
    model = Curso
    form_class = CursoForm
    template_name = "crud/form.html"
    pk_url_kwarg = "curso_pk"
    titulo = "Editar curso"
    descricao_form = "Atualize os dados do curso."

    def get_object(self, queryset=None):
        return self.curso


class CursoDeleteView(ProfessorDonoDoCursoMixin, DeleteView):
    template_name = "crud/confirm_delete.html"
    titulo = "Excluir curso"
    descricao = "A exclusão também removerá os módulos e matrículas do curso."

    def get_object(self, queryset=None):
        return self.curso

    def get_success_url(self):
        return reverse("cursos:cursos_list")

    def get_context_data(self, **kwargs):
        contexto = super().get_context_data(**kwargs)
        contexto.update(
            titulo=self.titulo,
            titulo_sessao=self.curso.titulo,
            descricao=self.descricao,
            url_voltar=reverse("cursos:curso_detail", args=[self.curso.pk]),
        )
        return contexto


class ModuloFormPageMixin:
    titulo = ""
    descricao_form = ""

    def get_form_kwargs(self):
        kwargs = super().get_form_kwargs()
        kwargs["curso"] = self.curso
        return kwargs

    def get_success_url(self):
        return reverse("cursos:curso_detail", args=[self.curso.pk])

    def get_context_data(self, **kwargs):
        contexto = super().get_context_data(**kwargs)
        contexto.update(
            titulo=self.titulo,
            titulo_sessao=self.curso.titulo,
            descricao=self.descricao_form,
            url_voltar=reverse("cursos:curso_detail", args=[self.curso.pk]),
            url_excluir=(
                reverse(
                    "cursos:modulo_excluir",
                    args=[self.curso.pk, self.object.pk],
                )
                if getattr(self, "object", None)
                else None
            ),
        )
        return contexto


class ModuloCreateView(
    ProfessorDonoDoCursoMixin,
    ModuloFormPageMixin,
    CreateView,
):
    model = Modulo
    form_class = ModuloForm
    template_name = "crud/form.html"
    titulo = "Novo módulo"
    descricao_form = "Preencha os dados para adicionar um módulo ao curso."


class ModuloUpdateView(
    ProfessorDonoDoCursoMixin,
    ModuloFormPageMixin,
    UpdateView,
):
    model = Modulo
    form_class = ModuloForm
    template_name = "crud/form.html"
    titulo = "Editar módulo"
    descricao_form = "Atualize os dados do módulo."

    def get_object(self, queryset=None):
        return get_object_or_404(
            Modulo,
            pk=self.kwargs["modulo_pk"],
            curso=self.curso,
        )


class ModuloDeleteView(ProfessorDonoDoCursoMixin, DeleteView):
    template_name = "crud/confirm_delete.html"
    titulo = "Excluir módulo"
    descricao = "As matérias, aulas e materiais do módulo também serão removidos."

    def get_object(self, queryset=None):
        return get_object_or_404(
            Modulo,
            pk=self.kwargs["modulo_pk"],
            curso=self.curso,
        )

    def get_success_url(self):
        return reverse("cursos:curso_detail", args=[self.curso.pk])

    def get_context_data(self, **kwargs):
        contexto = super().get_context_data(**kwargs)
        contexto.update(
            titulo=self.titulo,
            titulo_sessao=self.curso.titulo,
            descricao=self.descricao,
            url_voltar=reverse("cursos:curso_detail", args=[self.curso.pk]),
        )
        return contexto


class MateriaAlunoView(AlunoRequiredMixin, DetailView):
    """Aluno matriculado no curso vê as aulas e materiais da matéria (somente leitura)."""

    model = Materia
    template_name = "cursos/materia_aluno.html"
    context_object_name = "materia"
    queryset = Materia.objects.select_related("modulo__curso", "professor")

    def get_object(self, queryset=None):
        materia = super().get_object(queryset)
        matriculado = Matricula.objects.filter(
            aluno=self.request.user,
            curso=materia.modulo.curso,
        ).exists()
        if not matriculado:
            raise PermissionDenied
        return materia

    def get_context_data(self, **kwargs):
        contexto = super().get_context_data(**kwargs)
        contexto["aulas"] = self.object.aulas.prefetch_related("materiais")
        return contexto


# ---------------------------------------------------------------------------
# Área do professor
# ---------------------------------------------------------------------------
class PaginaFormMixin:
    """Preenche o contexto que o template crud/form.html (e
    crud/confirm_delete.html) espera, e volta para a matéria após salvar.

    Requer `self.materia` (carregado pelos mixins de professor).
    """

    titulo = ""
    url_excluir = None  # nome da URL de exclusão (só em views de edição)

    def get_url_voltar(self):
        return reverse("cursos:materia_detalhe", args=[self.materia.pk])

    def get_success_url(self):
        return self.get_url_voltar()

    def get_context_data(self, **kwargs):
        contexto = super().get_context_data(**kwargs)
        modulo = self.materia.modulo
        contexto.update(
            titulo=self.titulo,
            titulo_sessao=self.materia.nome,
            descricao=f"{modulo.titulo} · {modulo.curso.titulo}",
            url_voltar=self.get_url_voltar(),
            url_excluir=(
                reverse(f"cursos:{self.url_excluir}", args=[self.object.pk])
                if self.url_excluir and getattr(self, "object", None)
                else None
            ),
        )
        return contexto


class MinhasMateriasView(ProfessorRequiredMixin, ListView):
    """Home do professor: as matérias que ele leciona."""

    template_name = "professor/materias_list.html"
    context_object_name = "materias"

    def get_queryset(self):
        return (
            self.request.user.materias.select_related("modulo__curso")
            .annotate(total_aulas=Count("aulas"))
            .order_by("modulo__curso__titulo", "modulo__ordem", "ordem")
        )


class MateriaDetailView(ProfessorDaMateriaMixin, DetailView):
    """Aulas (e materiais) de uma matéria do professor."""

    template_name = "professor/materia_detail.html"
    context_object_name = "materia"

    def get_object(self, queryset=None):
        return self.materia  # já carregada e validada no mixin

    def get_context_data(self, **kwargs):
        contexto = super().get_context_data(**kwargs)
        contexto["aulas"] = self.materia.aulas.prefetch_related("materiais")
        return contexto


class AulaCreateView(ProfessorDaMateriaMixin, PaginaFormMixin, CreateView):
    form_class = AulaForm
    template_name = "crud/form.html"
    titulo = "Nova aula"

    def get_form_kwargs(self):
        kwargs = super().get_form_kwargs()
        kwargs["materia"] = self.materia
        return kwargs


class AulaUpdateView(ProfessorDaAulaMixin, PaginaFormMixin, UpdateView):
    form_class = AulaForm
    template_name = "crud/form.html"
    titulo = "Editar aula"
    url_excluir = "aula_excluir"

    def get_object(self, queryset=None):
        return self.aula

    def get_form_kwargs(self):
        kwargs = super().get_form_kwargs()
        kwargs["materia"] = self.materia
        return kwargs


class AulaDeleteView(ProfessorDaAulaMixin, PaginaFormMixin, DeleteView):
    template_name = "crud/confirm_delete.html"
    titulo = "Excluir aula"

    def get_object(self, queryset=None):
        return self.aula


class MaterialCreateView(ProfessorDaAulaMixin, PaginaFormMixin, CreateView):
    form_class = MaterialForm
    template_name = "crud/form.html"
    titulo = "Anexar material"

    def get_form_kwargs(self):
        kwargs = super().get_form_kwargs()
        kwargs["aula"] = self.aula
        return kwargs


class MaterialUpdateView(
    ProfessorDoMaterialMixin,
    PaginaFormMixin,
    UpdateView,
):
    form_class = MaterialForm
    template_name = "crud/form.html"
    titulo = "Editar material"
    url_excluir = "material_excluir"

    def get_object(self, queryset=None):
        return self.material

    def get_form_kwargs(self):
        kwargs = super().get_form_kwargs()
        kwargs["aula"] = self.aula
        return kwargs


class MaterialDeleteView(ProfessorDoMaterialMixin, PaginaFormMixin, DeleteView):
    template_name = "crud/confirm_delete.html"
    titulo = "Excluir material"

    def get_object(self, queryset=None):
        return self.material


@require_POST
def matricular_curso_view(request, curso_id):
    curso = get_object_or_404(Curso, pk=curso_id)
    url_curso = reverse("cursos:curso_detail", args=[curso.pk])

    if not request.user.is_authenticated:
        return redirect_to_login(
            url_curso,
            login_url=reverse("autenticacao:login"),
        )

    if request.user.papel != "aluno":
        messages.error(request, "Apenas alunos podem se matricular.")
        return redirect(url_curso)

    _, criada = Matricula.objects.get_or_create(
        aluno=request.user,
        curso=curso,
    )
    if criada:
        messages.success(request, "Matrícula realizada com sucesso!")
    else:
        messages.info(request, "Você já está matriculado neste curso.")

    return redirect(url_curso)
