from django.contrib.auth import get_user_model
from django.core.management.base import BaseCommand
from django.db import transaction

from core.models import Aula, Material, Matricula, Usuario
from cursos.models import Curso


SENHA_TESTE = "BuenasDemo2026!"


class Command(BaseCommand):
    help = "Cria dados de demonstração para o Buenas Connection."

    @transaction.atomic
    def handle(self, *args, **options):
        User = get_user_model()

        # 1. Criar professores e alunos.
        usuarios_demo = [
            {
                "username": "professora.ana",
                "first_name": "Ana",
                "last_name": "Souza",
                "email": "ana.professora@example.com",
                "papel": "professor",
            },
            {
                "username": "professor.carlos",
                "first_name": "Carlos",
                "last_name": "Lima",
                "email": "carlos.professor@example.com",
                "papel": "professor",
            },
            {
                "username": "aluna.maria",
                "first_name": "Maria",
                "last_name": "Silva",
                "email": "maria.aluna@example.com",
                "papel": "aluno",
            },
            {
                "username": "aluno.joao",
                "first_name": "João",
                "last_name": "Santos",
                "email": "joao.aluno@example.com",
                "papel": "aluno",
            },
            {
                "username": "aluna.julia",
                "first_name": "Júlia",
                "last_name": "Oliveira",
                "email": "julia.aluna@example.com",
                "papel": "aluno",
            },
        ]

        usuarios = {}

        for dados in usuarios_demo:
            papel = dados.pop("papel")
            username = dados["username"]

            user, criado = User.objects.get_or_create(
                username=username,
                defaults=dados,
            )

            if criado:
                user.set_password(SENHA_TESTE)
                user.save()

            Usuario.objects.get_or_create(
                usuario=user,
                defaults={"papel": papel},
            )

            usuarios[username] = user

        self.stdout.write(
            self.style.SUCCESS("Professores e alunos verificados.")
        )

        # 2. Criar cursos, aulas e materiais.
        dados_cursos = [
            {
                "nome": "Programação em Python",
                "descricao": "Fundamentos de programação com Python.",
                "carga_horaria": 60,
                "turno": "Vespertino",
                "online": True,
                "aulas": [
                    {
                        "titulo": "Introdução ao Python",
                        "descricao": "Conhecendo a linguagem e sua sintaxe.",
                        "materiais": [
                            {
                                "titulo": "Documentação do Python",
                                "url": "https://docs.python.org/3/",
                            },
                            {
                                "titulo": "Guia de introdução",
                                "url": "https://wiki.python.org/moin/BeginnersGuide",
                            },
                        ],
                    },
                    {
                        "titulo": "Variáveis e tipos de dados",
                        "descricao": "Aprendendo a armazenar e manipular dados.",
                        "materiais": [
                            {
                                "titulo": "Tutorial oficial",
                                "url": "https://docs.python.org/3/tutorial/",
                            },
                        ],
                    },
                ],
            },
            {
                "nome": "Desenvolvimento Web com Django",
                "descricao": "Construção de aplicações web usando Django.",
                "carga_horaria": 80,
                "turno": "Matutino",
                "online": True,
                "aulas": [
                    {
                        "titulo": "Introdução ao Django",
                        "descricao": "Estrutura de um projeto Django.",
                        "materiais": [
                            {
                                "titulo": "Documentação do Django",
                                "url": "https://docs.djangoproject.com/",
                            },
                        ],
                    },
                    {
                        "titulo": "Models e banco de dados",
                        "descricao": "Representação dos dados com modelos.",
                        "materiais": [
                            {
                                "titulo": "Tutorial de modelos",
                                "url": "https://docs.djangoproject.com/en/stable/topics/db/models/",
                            },
                        ],
                    },
                ],
            },
            {
                "nome": "HTML e CSS",
                "descricao": "Fundamentos para criação de páginas web.",
                "carga_horaria": 40,
                "turno": "Noturno",
                "online": True,
                "aulas": [
                    {
                        "titulo": "Estrutura HTML",
                        "descricao": "Elementos e estrutura de uma página.",
                        "materiais": [
                            {
                                "titulo": "MDN HTML",
                                "url": "https://developer.mozilla.org/pt-BR/docs/Web/HTML",
                            },
                        ],
                    },
                ],
            },
        ]

        cursos = {}

        for dados in dados_cursos:
            aulas_dados = dados.pop("aulas")
            nome = dados["nome"]

            curso, _ = Curso.objects.get_or_create(
                nome=nome,
                defaults=dados,
            )
            cursos[nome] = curso

            for ordem, dados_aula in enumerate(aulas_dados, start=1):
                materiais_dados = dados_aula.pop("materiais")

                aula, _ = Aula.objects.get_or_create(
                    curso=curso,
                    ordem=ordem,
                    defaults=dados_aula,
                )

                for dados_material in materiais_dados:
                    Material.objects.get_or_create(
                        aula=aula,
                        titulo=dados_material["titulo"],
                        defaults={
                            "descricao": "",
                            "url": dados_material["url"],
                        },
                    )

        self.stdout.write(
            self.style.SUCCESS("Cursos, aulas e materiais verificados.")
        )

        # 3. Criar matrículas.
        matriculas_demo = [
            ("aluna.maria", "Programação em Python"),
            ("aluna.maria", "Desenvolvimento Web com Django"),
            ("aluno.joao", "Programação em Python"),
            ("aluno.joao", "HTML e CSS"),
            ("aluna.julia", "HTML e CSS"),
        ]

        for username, nome_curso in matriculas_demo:
            Matricula.objects.get_or_create(
                aluno=usuarios[username],
                curso=cursos[nome_curso],
            )

        self.stdout.write(
            self.style.SUCCESS("Matrículas verificadas.")
        )
        self.stdout.write(
            self.style.SUCCESS("Seed concluído com sucesso!")
        )
        self.stdout.write(
            f"Senha dos usuários criados: {SENHA_TESTE}"
        )
