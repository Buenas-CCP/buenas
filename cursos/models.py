from django.conf import settings
from django.db import models

# Create your models here.
class Curso(models.Model):
    titulo = models.CharField(max_length=150)
    descricao = models.TextField()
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

    def __str__(self):
        return self.titulo
