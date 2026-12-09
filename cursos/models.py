from django.conf import settings
from django.db import models


class Curso(models.Model):
    """Curso de responsabilidade de um professor; matérias podem ter docentes próprios."""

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
    turno = models.CharField(
        max_length=1, choices=Turno.choices, default=Turno.MATUTINO
    )
    modalidade = models.CharField(
        max_length=1, choices=Modalidade.choices, default=Modalidade.PRESENCIAL
    )
    carga_horaria = models.PositiveIntegerField()
    professor = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.PROTECT,
        null=True,
        blank=True,
        related_name="cursos",
        limit_choices_to={"papel": "professor"},
        verbose_name="Professor responsável",
    )
    criado_em = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-criado_em"]

    def __str__(self):
        return self.titulo


class Modulo(models.Model):
    """Módulo de um curso, gerenciado pelo professor responsável."""

    curso = models.ForeignKey(
        Curso,
        on_delete=models.CASCADE,
        related_name="modulos",
    )
    titulo = models.CharField(max_length=150)
    descricao = models.TextField(blank=True)
    ordem = models.PositiveIntegerField(default=1)

    class Meta:
        ordering = ["curso_id", "ordem"]
        constraints = [
            models.UniqueConstraint(
                fields=["curso", "ordem"], name="modulo_ordem_unica_por_curso"
            ),
        ]

    def __str__(self):
        return f"{self.curso} - {self.titulo}"


class Materia(models.Model):
    """Cadastrada pelo superusuário (admin). Pertence a um módulo e é
    atribuída a um professor, que passa a gerenciar as aulas dela."""

    modulo = models.ForeignKey(
        Modulo,
        on_delete=models.CASCADE,
        related_name="materias",
    )
    professor = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="materias",
        limit_choices_to={"papel": "professor"},
    )
    nome = models.CharField(max_length=100)
    descricao = models.TextField(blank=True)
    ordem = models.PositiveIntegerField(default=1)

    class Meta:
        ordering = ["modulo_id", "ordem"]
        verbose_name = "matéria"
        verbose_name_plural = "matérias"
        constraints = [
            models.UniqueConstraint(
                fields=["modulo", "ordem"], name="materia_ordem_unica_por_modulo"
            ),
        ]

    def __str__(self):
        return f"{self.modulo} - {self.nome}"


class Aula(models.Model):
    """Cadastrada pelo professor da matéria."""

    materia = models.ForeignKey(
        Materia,
        on_delete=models.CASCADE,
        related_name="aulas",
    )
    titulo = models.CharField(max_length=150)
    conteudo = models.TextField(blank=True)
    ordem = models.PositiveIntegerField(default=1)

    class Meta:
        ordering = ["materia_id", "ordem"]
        constraints = [
            models.UniqueConstraint(
                fields=["materia", "ordem"], name="aula_ordem_unica_por_materia"
            ),
        ]

    def __str__(self):
        return f"{self.materia} - {self.titulo}"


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