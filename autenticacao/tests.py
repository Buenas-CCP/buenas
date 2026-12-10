from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse

from .models import Usuario


class CadastroTests(TestCase):
    def dados_cadastro(self, **overrides):
        dados = {
            "nome": "Nova Pessoa",
            "username": "nova.pessoa",
            "email": "nova.pessoa@example.com",
            "papel": Usuario.Papel.ALUNO,
            "senha": "SenhaForte#2036",
            "confirmar_senha": "SenhaForte#2036",
        }
        dados.update(overrides)
        return dados

    def test_cadastro_cria_usuario_com_senha_hash_e_autentica(self):
        resposta = self.client.post(
            reverse("autenticacao:cadastro"),
            self.dados_cadastro(papel=Usuario.Papel.PROFESSOR),
        )

        self.assertRedirects(resposta, reverse("core:home"))
        usuario = get_user_model().objects.get(username="nova.pessoa")
        self.assertEqual(usuario.email, "nova.pessoa@example.com")
        self.assertEqual(usuario.papel, Usuario.Papel.PROFESSOR)
        self.assertEqual(usuario.first_name, "Nova")
        self.assertEqual(usuario.last_name, "Pessoa")
        self.assertTrue(usuario.matricula_institucional.startswith("BUE-"))
        self.assertTrue(usuario.check_password("SenhaForte#2036"))
        self.assertNotEqual(usuario.password, "SenhaForte#2036")
        self.assertEqual(
            int(self.client.session["_auth_user_id"]),
            usuario.pk,
        )

    def test_cadastro_rejeita_usuario_e_email_duplicados_com_erros_visiveis(self):
        get_user_model().objects.create_user(
            username="existente",
            email="existente@example.com",
            password="SenhaForte#2036",
            matricula_institucional="BUE-EXISTENTE",
        )

        resposta = self.client.post(
            reverse("autenticacao:cadastro"),
            self.dados_cadastro(
                username="existente",
                email="EXISTENTE@example.com",
            ),
        )

        self.assertEqual(resposta.status_code, 200)
        self.assertContains(resposta, "Este nome de usuário já está em uso.")
        self.assertContains(resposta, "Este e-mail já está cadastrado.")
        self.assertEqual(get_user_model().objects.count(), 1)

    def test_cadastro_rejeita_senhas_diferentes_e_senha_fraca(self):
        resposta = self.client.post(
            reverse("autenticacao:cadastro"),
            self.dados_cadastro(
                senha="123",
                confirmar_senha="456",
            ),
        )

        self.assertEqual(resposta.status_code, 200)
        self.assertContains(resposta, "As senhas não coincidem.")
        form = resposta.context["form"]
        self.assertIn("senha", form.errors)
        self.assertIn("confirmar_senha", form.errors)
        self.assertFalse(
            get_user_model().objects.filter(username="nova.pessoa").exists()
        )

    def test_senha_incorreta_exibe_erro_no_formulario(self):
        resposta = self.client.post(
            reverse("autenticacao:login"),
            {"identificador": "inexistente", "senha": "senha-errada"},
        )

        self.assertEqual(resposta.status_code, 200)
        self.assertContains(resposta, "Identificador ou senha inválidos.")
        self.assertNotContains(resposta, "Notificações")

    def test_login_com_matricula_institucional_autentica_usuario(self):
        usuario = get_user_model().objects.create_user(
            username="aluna",
            email="aluna@example.com",
            password="SenhaForte#2036",
            matricula_institucional="BUE-ALUNA-001",
        )

        for identificador in (
            usuario.matricula_institucional,
            usuario.username,
            usuario.email,
        ):
            with self.subTest(identificador=identificador):
                resposta = self.client.post(
                    reverse("autenticacao:login"),
                    {
                        "identificador": identificador,
                        "senha": "SenhaForte#2036",
                    },
                )

                self.assertRedirects(resposta, reverse("autenticacao:painel"))
                self.assertEqual(
                    int(self.client.session["_auth_user_id"]),
                    usuario.pk,
                )
                self.client.logout()
