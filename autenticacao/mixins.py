from django.contrib.auth.mixins import LoginRequiredMixin
from django.core.exceptions import PermissionDenied
from django.shortcuts import get_object_or_404

from cursos.models import Aula, Curso, Materia, Material


class PapelRequiredMixin(LoginRequiredMixin):
    """Base: exige login e um papel específico. Não use direto.

    Anônimo -> redireciona para o login com ?next=.
    Logado com papel errado -> 403.
    """

    papel_requerido = None

    def dispatch(self, request, *args, **kwargs):
        if not request.user.is_authenticated:
            return self.handle_no_permission()
        if getattr(request.user, "papel", None) != self.papel_requerido:
            return self.handle_no_permission()  # logado -> PermissionDenied (403)
        return super().dispatch(request, *args, **kwargs)


class ProfessorRequiredMixin(PapelRequiredMixin):
    """Só professores acessam. Anônimo vai ao login; aluno recebe 403.

    Uso: class MinhasMateriasView(ProfessorRequiredMixin, ListView): ...
    """

    papel_requerido = "professor"


class AlunoRequiredMixin(PapelRequiredMixin):
    """Só alunos acessam. Anônimo vai ao login; professor recebe 403."""

    papel_requerido = "aluno"


class ProfessorDonoDoCursoMixin(ProfessorRequiredMixin):
    """Restringe a view ao professor com matéria atribuída no curso.

    Use em views cuja URL recebe ``<int:curso_pk>``. O curso carregado fica
    disponível em ``self.curso``. Deve vir antes da view base na herança.
    """

    def get_curso(self):
        return get_object_or_404(Curso, pk=self.kwargs["curso_pk"])

    def dispatch(self, request, *args, **kwargs):
        if (
            request.user.is_authenticated
            and getattr(request.user, "papel", None) == self.papel_requerido
        ):
            self.curso = self.get_curso()
            if not self.curso.modulos.filter(
                materias__professor_id=request.user.pk
            ).exists():
                raise PermissionDenied
        return super().dispatch(request, *args, **kwargs)


class ProfessorDaMateriaMixin(ProfessorRequiredMixin):
    """Professor só acessa matérias que ele leciona.

    Use em views cuja URL tem <int:materia_pk>. Carrega a matéria em
    `self.materia` e retorna 403 se ela for de outro professor.
    Deve vir ANTES da view base na herança.
    """

    def get_materia(self):
        return get_object_or_404(
            Materia.objects.select_related("modulo__curso"),
            pk=self.kwargs["materia_pk"],
        )

    def dispatch(self, request, *args, **kwargs):
        # Só carrega/valida o dono se já passou por login e papel;
        # caso contrário, o super() trata (login ou 403).
        if (
            request.user.is_authenticated
            and getattr(request.user, "papel", None) == self.papel_requerido
        ):
            self.materia = self.get_materia()
            if self.materia.professor_id != request.user.pk:
                raise PermissionDenied
        return super().dispatch(request, *args, **kwargs)


class ProfessorDaAulaMixin(ProfessorDaMateriaMixin):
    """Igual ao anterior, para views com <int:aula_pk> na URL.

    Carrega `self.aula` e `self.materia` (a matéria da aula).
    """

    def get_materia(self):
        self.aula = get_object_or_404(
            Aula.objects.select_related("materia__modulo__curso"),
            pk=self.kwargs["aula_pk"],
        )
        return self.aula.materia


class ProfessorDoMaterialMixin(ProfessorDaMateriaMixin):
    """Igual ao anterior, para views com <int:material_pk> na URL.

    Carrega `self.material`, `self.aula` e `self.materia`.
    """

    def get_materia(self):
        self.material = get_object_or_404(
            Material.objects.select_related("aula__materia__modulo__curso"),
            pk=self.kwargs["material_pk"],
        )
        self.aula = self.material.aula
        return self.aula.materia