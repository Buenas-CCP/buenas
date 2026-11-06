from django.db import models


# Create your models here.
class Matricula(models.Model):
    matricula = models.CharField(max_length=100, unique=True)
    usuario = models.ForeignKey('autenticacao.Usuario', on_delete=models.CASCADE)
    curso = models.ForeignKey('cursos.Curso', on_delete=models.CASCADE)
    data_matricula = models.DateTimeField(auto_now_add=True)
    matricula_ativa = models.BooleanField(default=True)

    class Meta:
        unique_together = ('usuario', 'curso')
