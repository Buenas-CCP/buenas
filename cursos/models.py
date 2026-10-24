from django.db import models

# Create your models here.


from django.db import models


class Curso(models.Model):
    nome = models.CharField(max_length=200)
    descricao = models.TextField()
    carga_horaria = models.PositiveIntegerField()
    turno = models.CharField(max_length=50)
    online = models.BooleanField(default=True)

    def __str__(self):
        return self.nome
