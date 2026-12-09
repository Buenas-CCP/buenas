from django.conf import settings
from django.db import models
from django.utils.translation import gettext_lazy as _


# Create your models here.
class Curso(models.Model):
    class Turno(models.TextChoices):
        MATUTINO = "M", "Matutino"
        VESPERTINO = "T", "Vespertino"
        NOTURNO = "N", "Noturno"

    class Modalidade(models.TextChoices):
        PRESENCIAL = "P", "Presencial"
        EAD = "E", "EAD"
        HIBRIDO = "H", "Híbrido"

    titulo = models.CharField(max_length=150)
    descricao = models.TextField()
    turno = models.CharField(max_length=1, choices=Turno.choices, default=Turno.MATUTINO)
    modalidade = models.CharField(max_length=1, choices=Modalidade.choices, default=Modalidade.PRESENCIAL)
    carga_horaria = models.PositiveIntegerField()
    professor = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="cursos",
    )
    criado_em = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-criado_em"]

    def __str__(self):
        return self.titulo


class Modulo(models.Model):
    curso = models.ForeignKey(
        Curso,
        on_delete=models.CASCADE,
        related_name="modulos",
    )
    titulo = models.CharField(max_length=150)
    descricao = models.TextField(blank=True)
    ordem = models.PositiveIntegerField(default=1)

    class Meta:
        ordering = ["curso", "ordem"]
        constraints = [
            models.UniqueConstraint(
                fields=["curso", "ordem"], name="modulo_ordem_unica_por_curso"
            ),
        ]

    def __str__(self):
        return f"{self.curso} - {self.titulo}"


class Aula(models.Model):
    modulo = models.ForeignKey(
        Modulo,
        on_delete=models.CASCADE,
        related_name="aulas",
    )
    titulo = models.CharField(max_length=150)
    conteudo = models.TextField(blank=True)
    ordem = models.PositiveIntegerField(default=1)

    class Meta:
        ordering = ["modulo", "ordem"]
        constraints = [
            models.UniqueConstraint(
                fields=["modulo", "ordem"], name="aula_ordem_unica_por_modulo"
            ),
        ]

    def __str__(self):
        return f"{self.modulo} - {self.titulo}"


class Material(models.Model):
    aula = models.ForeignKey(
        Aula,
        on_delete=models.CASCADE,
        related_name="materiais",
    )
    titulo = models.CharField(max_length=150)
    arquivo = models.FileField(upload_to="materiais/")
    data_criacao = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.titulo


class Materias(models.Model):
    materia = models.CharField(_("Materia"), max_length=50)

    def __str__(self):
        return self.materia