from django.db import models

# Create your models here.

from django.conf import settings
from django.db import models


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
