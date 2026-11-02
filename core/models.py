from django.db import models

# Create your models here.

from django.conf import settings

class Matricula(models.Model):
    aluno = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="matriculas"
    )

    curso = models.ForeignKey(
        "cursos.Curso",
        on_delete=models.CASCADE,
        related_name="matriculas"
    )

    data_matricula = models.DateTimeField(auto_now_add=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=["aluno", "curso"],
                name="unique_aluno_curso"
            )
        ]

    def __str__(self):
        return f"{self.aluno} - {self.curso}"


class Usuario(models.Model):
    PAPEIS = [
        ("aluno", "Aluno"),
        ("professor", "Professor"),
        ("admin", "Administrador"),
    ]

    usuario = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="perfil"
    )
    papel = models.CharField(
        max_length=20,
        choices=PAPEIS,
        default="aluno"
    )

    def __str__(self):
        return f"{self.usuario.username} - {self.get_papel_display()}"


class Aula(models.Model):
    curso = models.ForeignKey(
        "cursos.Curso",
        on_delete=models.CASCADE,
        related_name="aulas"
    )
    titulo = models.CharField(max_length=200)
    descricao = models.TextField(blank=True)
    ordem = models.PositiveIntegerField(default=1)

    class Meta:
        ordering = ["ordem"]
        constraints = [
            models.UniqueConstraint(
                fields=["curso", "ordem"],
                name="unique_ordem_aula_curso"
            )
        ]

    def __str__(self):
        return f"{self.curso.nome} - {self.titulo}"


class Material(models.Model):
    aula = models.ForeignKey(
        Aula,
        on_delete=models.CASCADE,
        related_name="materiais"
    )
    titulo = models.CharField(max_length=200)
    descricao = models.TextField(blank=True)
    url = models.URLField(blank=True)

    def __str__(self):
        return self.titulo


class Matricula(models.Model):
    aluno = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="matriculas"
    )
    curso = models.ForeignKey(
        "cursos.Curso",
        on_delete=models.CASCADE,
        related_name="matriculas"
    )
    data_matricula = models.DateTimeField(auto_now_add=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=["aluno", "curso"],
                name="unique_aluno_curso"
            )
        ]

    def __str__(self):
        return f"{self.aluno} - {self.curso}"

