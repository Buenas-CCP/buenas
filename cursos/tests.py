from django.contrib.auth import get_user_model
from django.contrib.auth.models import AnonymousUser
from django.core.exceptions import PermissionDenied
from django.http import HttpResponse
from django.test import RequestFactory, TestCase
from django.urls import reverse
from django.views import View

from autenticacao.mixins import ProfessorDonoDoCursoMixin
from autenticacao.models import Usuario
from core.models import Matricula
from .forms import ModuloForm
from .models import Aula, Curso, Materia, Material, Modulo


class CursoProtegidoView(ProfessorDonoDoCursoMixin, View):
    def get(self, request, *args, **kwargs):
        return HttpResponse(str(self.curso.pk))


class ProtecaoAreasCursosTests(TestCase):
    def setUp(self):
        self.aluno = get_user_model().objects.create_user(
            username="aluno",
            password="senha-segura",
            matricula_institucional="aluno-001",
            papel=Usuario.Papel.ALUNO,
        )
        self.professor = get_user_model().objects.create_user(
            username="professor",
            password="senha-segura",
            matricula_institucional="professor-001",
            papel=Usuario.Papel.PROFESSOR,
        )
        self.outro_professor = get_user_model().objects.create_user(
            username="outro-professor",
            password="senha-segura",
            matricula_institucional="professor-002",
            papel=Usuario.Papel.PROFESSOR,
        )
        self.curso = Curso.objects.create(
            titulo="Curso de teste",
            descricao="Descrição",
            carga_horaria=10,
            professor=self.professor,
        )
        self.modulo = Modulo.objects.create(
            curso=self.curso,
            titulo="Módulo de teste",
            ordem=1,
        )
        self.materia = Materia.objects.create(
            modulo=self.modulo,
            professor=self.professor,
            nome="Matéria do professor",
            ordem=1,
        )
        self.materia_alheia = Materia.objects.create(
            modulo=self.modulo,
            professor=self.outro_professor,
            nome="Matéria alheia",
            ordem=2,
        )
        self.aula = Aula.objects.create(
            materia=self.materia,
            titulo="Aula de teste",
            conteudo="Conteúdo",
            ordem=1,
        )
        self.aula_alheia = Aula.objects.create(
            materia=self.materia_alheia,
            titulo="Aula alheia",
            conteudo="Conteúdo",
            ordem=1,
        )
        self.curso_alheio = Curso.objects.create(
            titulo="Outro curso",
            descricao="Descrição",
            carga_horaria=10,
            professor=self.outro_professor,
        )
        self.curso_sem_materias = Curso.objects.create(
            titulo="Curso sem matérias",
            descricao="Descrição",
            carga_horaria=5,
            professor=self.professor,
        )
        modulo_alheio = Modulo.objects.create(
            curso=self.curso_alheio,
            titulo="Outro módulo",
            ordem=1,
        )
        Materia.objects.create(
            modulo=modulo_alheio,
            professor=self.outro_professor,
            nome="Matéria de outro curso",
            ordem=1,
        )

    def test_painel_exige_login_e_redireciona_com_next(self):
        url = reverse("autenticacao:painel")

        resposta = self.client.get(url)

        self.assertRedirects(
            resposta,
            f"{reverse('autenticacao:login')}?next={url}",
            fetch_redirect_response=False,
        )

    def test_professor_acessa_proprio_curso(self):
        request = RequestFactory().get(f"/cursos/{self.curso.pk}/editar/")
        request.user = self.professor

        resposta = CursoProtegidoView.as_view()(
            request,
            curso_pk=self.curso.pk,
        )

        self.assertEqual(resposta.status_code, 200)
        self.assertEqual(resposta.content.decode(), str(self.curso.pk))

    def test_painel_lista_curso_proprio_sem_materias(self):
        self.client.force_login(self.professor)

        resposta = self.client.get(reverse("autenticacao:painel"))

        self.assertContains(resposta, self.curso_sem_materias.titulo)

    def test_professor_nao_acessa_curso_de_outro_professor(self):
        request = RequestFactory().get(
            f"/cursos/{self.curso_alheio.pk}/editar/"
        )
        request.user = self.professor

        with self.assertRaises(PermissionDenied):
            CursoProtegidoView.as_view()(
                request,
                curso_pk=self.curso_alheio.pk,
            )

    def test_professor_cria_curso_com_propriedade_e_redireciona(self):
        self.client.force_login(self.professor)

        resposta = self.client.post(
            reverse("cursos:curso_criar"),
            {
                "titulo": "Novo curso",
                "descricao": "Descrição do novo curso",
                "turno": Curso.Turno.MATUTINO,
                "modalidade": Curso.Modalidade.EAD,
                "carga_horaria": 20,
            },
        )

        curso = Curso.objects.get(titulo="Novo curso")
        self.assertEqual(curso.professor, self.professor)
        self.assertRedirects(
            resposta,
            reverse("cursos:curso_detail", args=[curso.pk]),
        )

    def test_usuario_anonimo_e_aluno_nao_criam_cursos(self):
        url = reverse("cursos:curso_criar")

        resposta_anonimo = self.client.get(url)
        self.assertRedirects(
            resposta_anonimo,
            f"{reverse('autenticacao:login')}?next={url}",
            fetch_redirect_response=False,
        )

        self.client.force_login(self.aluno)
        resposta_aluno = self.client.get(url)
        self.assertEqual(resposta_aluno.status_code, 403)

    def test_professor_edita_proprio_curso(self):
        self.client.force_login(self.professor)

        resposta = self.client.post(
            reverse("cursos:curso_editar", args=[self.curso.pk]),
            {
                "titulo": "Curso atualizado",
                "descricao": "Nova descrição",
                "turno": Curso.Turno.NOTURNO,
                "modalidade": Curso.Modalidade.HIBRIDO,
                "carga_horaria": 30,
            },
        )

        self.curso.refresh_from_db()
        self.assertEqual(self.curso.titulo, "Curso atualizado")
        self.assertEqual(self.curso.professor, self.professor)
        self.assertRedirects(
            resposta,
            reverse("cursos:curso_detail", args=[self.curso.pk]),
        )

    def test_professor_exclui_curso_e_redireciona_para_catalogo(self):
        self.client.force_login(self.professor)
        url = reverse("cursos:curso_excluir", args=[self.curso.pk])

        self.assertEqual(self.client.get(url).status_code, 200)
        resposta = self.client.post(url)

        self.assertRedirects(resposta, reverse("cursos:cursos_list"))
        self.assertFalse(Curso.objects.filter(pk=self.curso.pk).exists())
        self.assertFalse(Modulo.objects.filter(pk=self.modulo.pk).exists())

    def test_professor_nao_edita_curso_de_outro_professor(self):
        self.client.force_login(self.professor)

        resposta = self.client.get(
            reverse("cursos:curso_editar", args=[self.curso_alheio.pk])
        )

        self.assertEqual(resposta.status_code, 403)

    def test_carga_horaria_invalida_exibe_erro_no_formulario(self):
        self.client.force_login(self.professor)

        resposta = self.client.post(
            reverse("cursos:curso_criar"),
            {
                "titulo": "Curso inválido",
                "descricao": "Descrição",
                "turno": Curso.Turno.MATUTINO,
                "modalidade": Curso.Modalidade.EAD,
                "carga_horaria": 0,
            },
        )

        self.assertEqual(resposta.status_code, 200)
        self.assertContains(resposta, "A carga horária deve ser maior que zero.")
        self.assertFalse(Curso.objects.filter(titulo="Curso inválido").exists())

    def test_professor_exclui_curso_com_confirmacao_e_redirecionamento(self):
        url = reverse("cursos:curso_excluir", args=[self.curso.pk])
        self.client.force_login(self.professor)

        resposta_confirmacao = self.client.get(url)
        self.assertEqual(resposta_confirmacao.status_code, 200)
        self.assertContains(resposta_confirmacao, "Tem certeza")

        resposta = self.client.post(url)

        self.assertRedirects(resposta, reverse("cursos:cursos_list"))
        self.assertFalse(Curso.objects.filter(pk=self.curso.pk).exists())
        self.assertFalse(Modulo.objects.filter(pk=self.modulo.pk).exists())

    def test_professor_cria_modulo_e_redireciona_ao_curso(self):
        self.client.force_login(self.professor)

        resposta = self.client.post(
            reverse("cursos:modulo_criar", args=[self.curso.pk]),
            {
                "titulo": "Novo módulo",
                "descricao": "Descrição do módulo",
                "ordem": 2,
            },
        )

        modulo = Modulo.objects.get(curso=self.curso, titulo="Novo módulo")
        self.assertRedirects(
            resposta,
            reverse("cursos:curso_detail", args=[self.curso.pk]),
        )
        self.assertEqual(modulo.ordem, 2)

    def test_professor_edita_modulo_do_proprio_curso(self):
        self.client.force_login(self.professor)

        resposta = self.client.post(
            reverse(
                "cursos:modulo_editar",
                args=[self.curso.pk, self.modulo.pk],
            ),
            {
                "titulo": "Módulo atualizado",
                "descricao": "Nova descrição",
                "ordem": 1,
            },
        )

        self.modulo.refresh_from_db()
        self.assertEqual(self.modulo.titulo, "Módulo atualizado")
        self.assertRedirects(
            resposta,
            reverse("cursos:curso_detail", args=[self.curso.pk]),
        )

    def test_professor_exclui_modulo_e_retorna_ao_curso(self):
        self.client.force_login(self.professor)
        url = reverse(
            "cursos:modulo_excluir",
            args=[self.curso.pk, self.modulo.pk],
        )

        resposta = self.client.post(url)

        self.assertRedirects(
            resposta,
            reverse("cursos:curso_detail", args=[self.curso.pk]),
        )
        self.assertFalse(Modulo.objects.filter(pk=self.modulo.pk).exists())
        self.assertTrue(Curso.objects.filter(pk=self.curso.pk).exists())

    def test_professor_exclui_modulo_e_retorna_ao_curso(self):
        self.client.force_login(self.professor)
        url = reverse(
            "cursos:modulo_excluir",
            args=[self.curso.pk, self.modulo.pk],
        )

        resposta = self.client.post(url)

        self.assertRedirects(
            resposta,
            reverse("cursos:curso_detail", args=[self.curso.pk]),
        )
        self.assertFalse(Modulo.objects.filter(pk=self.modulo.pk).exists())
        self.assertTrue(Curso.objects.filter(pk=self.curso.pk).exists())

    def test_professor_nao_cria_modulo_em_curso_alheio(self):
        self.client.force_login(self.professor)

        resposta = self.client.get(
            reverse("cursos:modulo_criar", args=[self.curso_alheio.pk])
        )

        self.assertEqual(resposta.status_code, 403)

    def test_modulo_nao_pode_ser_editado_por_url_de_outro_curso(self):
        self.client.force_login(self.professor)
        modulo_alheio = Modulo.objects.create(
            curso=self.curso_alheio,
            titulo="Módulo alheio",
            ordem=2,
        )

        resposta = self.client.get(
            reverse(
                "cursos:modulo_editar",
                args=[self.curso.pk, modulo_alheio.pk],
            )
        )

        self.assertEqual(resposta.status_code, 404)

    def test_ordem_duplicada_exibe_erro_sem_criar_modulo(self):
        self.client.force_login(self.professor)

        resposta = self.client.post(
            reverse("cursos:modulo_criar", args=[self.curso.pk]),
            {
                "titulo": "Módulo duplicado",
                "descricao": "Descrição",
                "ordem": self.modulo.ordem,
            },
        )

        self.assertEqual(resposta.status_code, 200)
        self.assertContains(
            resposta,
            "Já existe um módulo com essa ordem neste curso.",
        )
        self.assertFalse(
            Modulo.objects.filter(curso=self.curso, titulo="Módulo duplicado").exists()
        )

    def test_modulo_form_aceita_ordem_atual_e_detecta_outra_existente(self):
        mesmo_modulo = ModuloForm(
            data={"titulo": "Atualizado", "descricao": "", "ordem": 1},
            curso=self.curso,
            instance=self.modulo,
        )
        self.assertTrue(mesmo_modulo.is_valid(), mesmo_modulo.errors)

        outro_modulo = ModuloForm(
            data={"titulo": "Duplicado", "descricao": "", "ordem": 1},
            curso=self.curso,
        )
        self.assertFalse(outro_modulo.is_valid())
        self.assertIn("ordem", outro_modulo.errors)

    def test_detalhe_de_curso_sem_modulos_continua_renderizando(self):
        resposta = self.client.get(
            reverse("cursos:curso_detail", args=[self.curso_sem_materias.pk])
        )

        self.assertEqual(resposta.status_code, 200)
        self.assertContains(
            resposta,
            "Este curso ainda não possui módulos cadastrados.",
        )

    def test_professor_edita_material_da_propria_aula(self):
        material = Material.objects.create(
            aula=self.aula,
            titulo="Material antigo",
            arquivo="materiais/existente.txt",
        )
        self.client.force_login(self.professor)

        resposta = self.client.post(
            reverse("cursos:material_editar", args=[material.pk]),
            {"titulo": "Material atualizado"},
        )

        material.refresh_from_db()
        self.assertEqual(material.titulo, "Material atualizado")
        self.assertEqual(
            resposta.url,
            reverse("cursos:materia_detalhe", args=[self.materia.pk]),
        )

    def test_mixin_de_curso_redireciona_anonimo_com_next(self):
        url = f"/cursos/{self.curso.pk}/editar/"
        request = RequestFactory().get(url)
        request.user = AnonymousUser()

        resposta = CursoProtegidoView.as_view()(
            request,
            curso_pk=self.curso.pk,
        )

        self.assertRedirects(
            resposta,
            f"{reverse('autenticacao:login')}?next={url}",
            fetch_redirect_response=False,
        )

    def test_anonimo_e_redirecionado_com_next(self):
        url = reverse("cursos:minhas_materias")
        resposta = self.client.get(url)

        self.assertRedirects(
            resposta,
            f"{reverse('autenticacao:login')}?next={url}",
            fetch_redirect_response=False,
        )

    def test_aluno_na_area_do_professor_recebe_403(self):
        self.client.force_login(self.aluno)

        resposta = self.client.get(reverse("cursos:minhas_materias"))

        self.assertEqual(resposta.status_code, 403)

    def test_professor_nao_acessa_materia_de_outro_professor(self):
        self.client.force_login(self.professor)

        resposta = self.client.get(
            reverse(
                "cursos:materia_detalhe",
                args=[self.materia_alheia.pk],
            )
        )

        self.assertEqual(resposta.status_code, 403)

    def test_professor_edita_material_da_propria_aula(self):
        material = Material.objects.create(
            aula=self.aula,
            titulo="Material anterior",
            arquivo="materiais/existente.txt",
        )
        self.client.force_login(self.professor)

        resposta = self.client.post(
            reverse("cursos:material_editar", args=[material.pk]),
            {"titulo": "Material atualizado"},
        )

        material.refresh_from_db()
        self.assertEqual(material.titulo, "Material atualizado")
        self.assertRedirects(
            resposta,
            reverse("cursos:materia_detalhe", args=[self.materia.pk]),
        )

    def test_professor_so_edita_e_exclui_aula_da_propria_materia(self):
        self.client.force_login(self.professor)
        url_editar_propria = reverse("cursos:aula_editar", args=[self.aula.pk])
        url_editar_alheia = reverse(
            "cursos:aula_editar", args=[self.aula_alheia.pk]
        )
        url_excluir_propria = reverse("cursos:aula_excluir", args=[self.aula.pk])
        url_excluir_alheia = reverse(
            "cursos:aula_excluir", args=[self.aula_alheia.pk]
        )

        resposta_edicao = self.client.post(
            url_editar_propria,
            {"titulo": "Aula atualizada", "conteudo": "Novo conteúdo", "ordem": 1},
        )
        self.assertRedirects(
            resposta_edicao,
            reverse("cursos:materia_detalhe", args=[self.materia.pk]),
        )
        self.aula.refresh_from_db()
        self.assertEqual(self.aula.titulo, "Aula atualizada")
        self.assertEqual(self.client.get(url_editar_alheia).status_code, 403)
        self.assertEqual(self.client.post(url_excluir_alheia).status_code, 403)

        resposta_exclusao = self.client.post(url_excluir_propria)
        self.assertRedirects(
            resposta_exclusao,
            reverse("cursos:materia_detalhe", args=[self.materia.pk]),
        )
        self.assertFalse(Aula.objects.filter(pk=self.aula.pk).exists())
        self.assertTrue(Aula.objects.filter(pk=self.aula_alheia.pk).exists())

    def test_papeis_nao_acessam_area_exclusiva_do_outro(self):
        self.client.force_login(self.professor)
        resposta_professor = self.client.get(
            reverse("cursos:materia_aluno", args=[self.materia.pk])
        )
        self.assertEqual(resposta_professor.status_code, 403)

        self.client.force_login(self.aluno)
        resposta_aluno = self.client.get(reverse("cursos:minhas_materias"))
        self.assertEqual(resposta_aluno.status_code, 403)

    def test_aluno_sem_matricula_nao_le_materia(self):
        self.client.force_login(self.aluno)

        resposta = self.client.get(
            reverse("cursos:materia_aluno", args=[self.materia.pk])
        )

        self.assertEqual(resposta.status_code, 403)

    def test_aluno_logado_le_materia_e_aulas(self):
        Matricula.objects.create(aluno=self.aluno, curso=self.curso)
        self.client.force_login(self.aluno)

        resposta = self.client.get(
            reverse("cursos:materia_aluno", args=[self.materia.pk])
        )

        self.assertEqual(resposta.status_code, 200)
        self.assertContains(resposta, "Matéria do professor")
        self.assertContains(resposta, "Aula de teste")

    def test_aluno_pode_matricular_se_uma_vez(self):
        self.client.force_login(self.aluno)
        url_matricula = reverse("cursos:matricular", args=[self.curso.pk])
        url_curso = reverse("cursos:curso_detail", args=[self.curso.pk])

        resposta = self.client.post(url_matricula)

        self.assertRedirects(resposta, url_curso)
        self.assertEqual(
            Matricula.objects.filter(aluno=self.aluno, curso=self.curso).count(),
            1,
        )
        self.assertContains(self.client.get(url_curso), "Matriculado")

        self.client.post(url_matricula)
        self.assertEqual(
            Matricula.objects.filter(aluno=self.aluno, curso=self.curso).count(),
            1,
        )

    def test_apenas_alunos_podem_se_matricular(self):
        self.client.force_login(self.professor)
        url_matricula = reverse("cursos:matricular", args=[self.curso.pk])

        resposta = self.client.post(url_matricula)

        self.assertRedirects(
            resposta,
            reverse("cursos:curso_detail", args=[self.curso.pk]),
        )
        self.assertFalse(
            Matricula.objects.filter(
                aluno=self.professor,
                curso=self.curso,
            ).exists()
        )

    def test_matricula_rejeita_metodo_get(self):
        url_matricula = reverse("cursos:matricular", args=[self.curso.pk])

        resposta = self.client.get(url_matricula)

        self.assertEqual(resposta.status_code, 405)
