from django.contrib.auth import get_user_model
from django.core.files.base import ContentFile
from django.core.management.base import BaseCommand
from django.db import transaction

from cursos.models import Aula, Curso, Materia, Material
from matriculas.models import Matricula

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
                "matricula_institucional": "demo-professora-ana",
            },
            {
                "username": "professor.carlos",
                "first_name": "Carlos",
                "last_name": "Lima",
                "email": "carlos.professor@example.com",
                "papel": "professor",
                "matricula_institucional": "demo-professor-carlos",
            },
            {
                "username": "aluna.maria",
                "first_name": "Maria",
                "last_name": "Silva",
                "email": "maria.aluna@example.com",
                "papel": "aluno",
                "matricula_institucional": "demo-aluna-maria",
            },
            {
                "username": "aluno.joao",
                "first_name": "João",
                "last_name": "Santos",
                "email": "joao.aluno@example.com",
                "papel": "aluno",
                "matricula_institucional": "demo-aluno-joao",
            },
            {
                "username": "aluna.julia",
                "first_name": "Júlia",
                "last_name": "Oliveira",
                "email": "julia.aluna@example.com",
                "papel": "aluno",
                "matricula_institucional": "demo-aluna-julia",
            },
        ]

        usuarios = {}

        for dados in usuarios_demo:
            papel = dados["papel"]
            username = dados["username"]

            user, criado = User.objects.get_or_create(
                username=username,
                defaults={
                    campo: valor for campo, valor in dados.items() if campo != "papel"
                },
            )

            if criado:
                user.set_password(SENHA_TESTE)
                user.papel = papel
                user.save()
            elif user.papel != papel:
                user.papel = papel
                user.save(update_fields=["papel"])

            usuarios[username] = user

        self.stdout.write(self.style.SUCCESS("Professores e alunos verificados."))

        # 2. Criar cursos, matérias, aulas e materiais.
        dados_cursos = [
            {
                "titulo": "Programação em Python",
                "descricao": "Fundamentos de programação com Python.",
                "carga_horaria": 60,
                "turno": "T",
                "modalidade": "E",
                "modulos": [
                    {
                        "titulo": "Fundamentos de Python",
                        "descricao": "Conhecendo a linguagem e sua sintaxe.",
                        "aulas": [
                            {
                                "titulo": "Introdução ao Python",
                                "conteudo": "Conhecendo a linguagem e sua sintaxe.",
                                "materiais": [
                                    ("Documentação do Python", "https://docs.python.org/3/"),
                                    ("Guia de introdução", "https://wiki.python.org/moin/BeginnersGuide"),
                                ],
                            },
                            {
                                "titulo": "Variáveis e tipos de dados",
                                "conteudo": "Aprendendo a armazenar e manipular dados.",
                                "materiais": [
                                    ("Tutorial oficial", "https://docs.python.org/3/tutorial/"),
                                ],
                            },
                        ],
                    },
                ],
            },
            {
                "titulo": "Desenvolvimento Web com Django",
                "descricao": "Construção de aplicações web usando Django.",
                "carga_horaria": 80,
                "turno": "M",
                "modalidade": "E",
                "modulos": [
                    {
                        "titulo": "Desenvolvimento com Django",
                        "descricao": "Construção de aplicações web usando Django.",
                        "aulas": [
                            {
                                "titulo": "Introdução ao Django",
                                "conteudo": "Estrutura de um projeto Django.",
                                "materiais": [
                                    ("Documentação do Django", "https://docs.djangoproject.com/"),
                                ],
                            },
                            {
                                "titulo": "Models e banco de dados",
                                "conteudo": "Representação dos dados com modelos.",
                                "materiais": [
                                    (
                                        "Tutorial de modelos",
                                        "https://docs.djangoproject.com/en/stable/topics/db/models/",
                                    ),
                                ],
                            },
                        ],
                    },
                ],
            },
            {
                "titulo": "HTML e CSS",
                "descricao": "Fundamentos para criação de páginas web.",
                "carga_horaria": 40,
                "turno": "N",
                "modalidade": "E",
                "modulos": [
                    {
                        "titulo": "Fundamentos de HTML e CSS",
                        "descricao": "Fundamentos para criação de páginas web.",
                        "aulas": [
                            {
                                "titulo": "Estrutura HTML",
                                "conteudo": "Elementos e estrutura de uma página.",
                                "materiais": [
                                    (
                                        "MDN HTML",
                                        "https://developer.mozilla.org/pt-BR/docs/Web/HTML",
                                    ),
                                ],
                            },
                        ],
                    },
                ],
            },
        ]

        cursos = {}

        for dados in dados_cursos:
            modulos_dados = dados.pop("modulos")
            nome = dados["titulo"]
            professor = usuarios[
                "professor.carlos"
                if "Django" in nome
                else "professora.ana"
            ]

            curso, _ = Curso.objects.get_or_create(
                titulo=nome,
                defaults={**dados, "professor": professor},
            )
            if curso.professor_id != professor.pk:
                curso.professor = professor
                curso.save(update_fields=["professor"])
            cursos[nome] = curso

            for ordem_modulo, dados_modulo in enumerate(modulos_dados, start=1):
                aulas_dados = dados_modulo.pop("aulas")
                modulo, _ = curso.modulos.get_or_create(
                    ordem=ordem_modulo,
                    defaults=dados_modulo,
                )

                materia, _ = Materia.objects.get_or_create(
                    modulo=modulo,
                    ordem=1,
                    defaults={
                        "nome": modulo.titulo,
                        "professor": professor,
                    },
                )
                if materia.professor_id != professor.id:
                    materia.professor = professor
                    materia.save(update_fields=["professor"])

                for ordem_aula, dados_aula in enumerate(aulas_dados, start=1):
                    materiais_dados = dados_aula.pop("materiais")

                    aula, _ = Aula.objects.get_or_create(
                        materia=materia,
                        ordem=ordem_aula,
                        defaults=dados_aula,
                    )

                    for titulo_material, url_material in materiais_dados:
                        material, criado = Material.objects.get_or_create(
                            aula=aula,
                            titulo=titulo_material,
                        )
                        if criado:
                            material.arquivo.save(
                                f"{titulo_material.lower().replace(' ', '-')}.txt",
                                ContentFile(f"Material de referência: {url_material}\n"),
                                save=True,
                            )

        self.stdout.write(self.style.SUCCESS("Cursos, aulas e materiais verificados."))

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
                usuario=usuarios[username],
                curso=cursos[nome_curso],
                defaults={
                    "matricula": f"DEMO-{username}-{nome_curso.lower().replace(' ', '-')}",
                },
            )

        self.stdout.write(self.style.SUCCESS("Matrículas verificadas."))
        self.stdout.write(self.style.SUCCESS("Seed concluído com sucesso!"))
        self.stdout.write(f"Senha dos usuários criados: {SENHA_TESTE}")
