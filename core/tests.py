from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse

from autenticacao.models import Usuario
from cursos.models import Aula, Curso, Materia, Modulo

from .models import Matricula


class HomePorPapelTests(TestCase):
    def setUp(self):
        User = get_user_model()
        self.professor = User.objects.create_user(
            username="prof",
            password="senha-segura",
            first_name="Ana",
            matricula_institucional="prof-001",
            papel=Usuario.Papel.PROFESSOR,
        )
        self.aluno = User.objects.create_user(
            username="aluno",
            password="senha-segura",
            first_name="Maria",
            matricula_institucional="aluno-001",
            papel=Usuario.Papel.ALUNO,
        )
        self.curso = Curso.objects.create(
            titulo="Curso de Python",
            descricao="Descrição",
            carga_horaria=10,
            professor=self.professor,
        )
        self.outro_curso = Curso.objects.create(
            titulo="Curso de HTML",
            descricao="Descrição",
            carga_horaria=5,
            professor=self.professor,
        )
        modulo = Modulo.objects.create(curso=self.curso, titulo="Módulo 1", ordem=1)
        self.materia = Materia.objects.create(
            modulo=modulo, professor=self.professor, nome="Fundamentos", ordem=1
        )
        Aula.objects.create(materia=self.materia, titulo="Aula 1", ordem=1)

    def test_visitante_ve_home_publica_com_titulo_dos_cursos(self):
        resposta = self.client.get(reverse("core:home"))

        self.assertTemplateUsed(resposta, "core/home.html")
        self.assertContains(resposta, "Criar conta")
        self.assertContains(resposta, "Curso de Python")

    def test_professor_ve_home_do_professor(self):
        self.client.force_login(self.professor)

        resposta = self.client.get(reverse("core:home"))

        self.assertTemplateUsed(resposta, "core/home_professor.html")
        self.assertContains(resposta, "Curso de Python")
        self.assertContains(resposta, "Fundamentos")
        self.assertContains(resposta, "Novo curso")

    def test_professor_ve_quantidade_de_alunos_matriculados(self):
        Matricula.objects.create(aluno=self.aluno, curso=self.curso)
        self.client.force_login(self.professor)

        resposta = self.client.get(reverse("core:home"))

        self.assertContains(resposta, "1 aluno matriculado")

    def test_aluno_ve_home_do_aluno_com_cursos_matriculados(self):
        Matricula.objects.create(aluno=self.aluno, curso=self.curso)
        self.client.force_login(self.aluno)

        resposta = self.client.get(reverse("core:home"))

        self.assertTemplateUsed(resposta, "core/home_aluno.html")
        self.assertContains(resposta, "Olá, Maria")
        self.assertContains(resposta, "Abrir curso")
        self.assertContains(resposta, "Fundamentos")
        # curso em que não está matriculado aparece só como sugestão
        self.assertEqual(
            [c.pk for c in resposta.context["sugestoes"]], [self.outro_curso.pk]
        )

    def test_aluno_sem_matricula_ve_mensagem_vazia(self):
        self.client.force_login(self.aluno)

        resposta = self.client.get(reverse("core:home"))

        self.assertContains(resposta, "ainda não está matriculado")


class MatriculaModelTests(TestCase):
    def test_aluno_nao_se_matricula_duas_vezes_no_mesmo_curso(self):
        from django.db import IntegrityError, transaction

        aluno = get_user_model().objects.create_user(
            username="a", password="x", matricula_institucional="a-1"
        )
        curso = Curso.objects.create(
            titulo="C", descricao="d", carga_horaria=1
        )
        Matricula.objects.create(aluno=aluno, curso=curso)

        with self.assertRaises(IntegrityError), transaction.atomic():
            Matricula.objects.create(aluno=aluno, curso=curso)
