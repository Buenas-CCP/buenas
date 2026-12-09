import uuid

from django.contrib.auth.models import AbstractUser
from django.db import models
from django.utils.translation import gettext_lazy as _


def gerar_matricula_institucional() -> str:
    return f"BUE-{uuid.uuid4().hex.upper()}"


class Usuario(AbstractUser):
    class Papel(models.TextChoices):
        PROFESSOR = "professor", _("Professor")
        ALUNO = "aluno", _("Aluno")

    papel = models.CharField(
        _("Papel"),
        max_length=20,
        choices=Papel.choices,
        default=Papel.ALUNO,
    )

    matricula_institucional = models.CharField(
        _("Matrícula Institucional"),
        max_length=50,
        unique=True
    )

    data_nascimento = models.DateField(
        _("Data de nascimento"),
        null=True,
        blank=True,
    )

    telefone = models.CharField(
        _("Telefone"),
        max_length=17,
        blank=True,
    )

    endereco = models.CharField(
        _("Endereço"),
        max_length=255,
        blank=True,
    )

    cpf = models.CharField(
        _("CPF"),
        max_length=14,
        unique=True,
        null=True,
        blank=True,
    )

    data_ingresso = models.DateField(
        _("Data de ingresso"),
        auto_now_add=True,
    )

    foto_perfil = models.ImageField(
        _("Foto de perfil"),
        upload_to="perfis/",
        blank=True,
        null=True,
    )

    observacoes = models.TextField(
        _("Observações"),
        blank=True
    )


class Professor(models.Model):
    class Formacao(models.TextChoices):
        ENSINO_MEDIO = 'ensino_medio', _('Ensino Médio')
        TECNICO = 'tecnico', _('Técnico')
        TECNOLOGO = 'tecnologo', _('Tecnólogo')
        LICENCIATURA = 'licenciatura', _('Licenciatura')
        BACHARELADO = 'bacharelado', _('Bacharelado')
        ESPECIALIZACAO = 'especializacao', _('Especialização')
        MBA = 'mba', _('MBA')
        MESTRADO = 'mestrado', _('Mestrado')
        DOUTORADO = 'doutorado', _('Doutorado')
        POS_DOUTORADO = 'pos_doutorado', _('Pós-Doutorado')

    usuario = models.OneToOneField(
        Usuario,
        related_name="professor",
        on_delete=models.CASCADE,
    )

    especialidade = models.ManyToManyField(
        "cursos.Materia",
        related_name="professores_especialidade",
        verbose_name=_("Especialidade"),
    )

    nivel_formacao = models.CharField(
        _("Nível de formação"),
        max_length=30,
        choices=Formacao.choices,
    )

    def __str__(self):
        return self.usuario.get_full_name()


class Aluno(models.Model):
    usuario = models.OneToOneField(
        Usuario,
        related_name="aluno",
        on_delete=models.CASCADE,
    )

    data_conclusao_prevista = models.DateField(
        _("Data de conclusão prevista"),
        auto_now=False,
        auto_now_add=False,
        blank=True,
        null=True,
    )

    data_conclusao = models.DateField(
        _("Data de conclusão"),
        auto_now=False,
        auto_now_add=False,
        blank=True,
        null=True,
    )

    def __str__(self):
        return self.usuario.get_full_name()
