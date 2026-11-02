from django.contrib.auth.models import AbstractUser
from django.db import models


# Create your models here.
class Usuario(AbstractUser):
    class Papel(models.TextChoices):
        PROFESSOR = 'professor', 'Professor'
        ALUNO = 'aluno', 'Aluno'

    papel = models.CharField(
        max_length=20,
        choices=Papel.choices,
        default=Papel.ALUNO,
    )