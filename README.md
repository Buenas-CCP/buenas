# Buenas Connection

Plataforma web de cursos online para professores e alunos, desenvolvida com
Django. Professores organizam cursos, módulos, aulas e materiais didáticos;
alunos exploram o catálogo, matriculam-se e acompanham o conteúdo dos cursos.

## Funcionalidades

- Cadastro de contas de aluno e professor, login, logout, perfil e alteração de senha.
- Login com nome de usuário, e-mail ou matrícula institucional.
- Catálogo público de cursos e detalhes com módulos e matérias.
- Criação, edição e exclusão de cursos e módulos pelo professor responsável.
- Gerenciamento de aulas e materiais das matérias atribuídas ao professor.
- Matrícula única por aluno e curso e painéis específicos por papel.
- Autorização por papel e propriedade, com páginas de confirmação para exclusões.
- Django Admin para administração de cursos, módulos e matérias.

## Tecnologias

- Python e Django 6.1
- SQLite para desenvolvimento local ou PostgreSQL
- HTML, CSS e JavaScript
- Docker Compose (opcional, para PostgreSQL)

## Configuração local

Use uma versão de Python compatível com Django 6.1.

1. Clone o repositório e entre na pasta:

   ```bash
   git clone https://github.com/Buenas-CCP/buenas.git
   cd buenas
   ```

2. Crie e ative um ambiente virtual:

   Linux/macOS:

   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   ```

   Windows PowerShell:

   ```powershell
   py -m venv .venv
   .\.venv\Scripts\Activate.ps1
   ```

3. Instale as dependências:

   ```bash
   python -m pip install -r requirements.txt
   ```

4. Crie o arquivo local de configuração a partir do exemplo:

   Linux/macOS:

   ```bash
   cp .env.example .env
   ```

   Windows PowerShell:

   ```powershell
   Copy-Item .env.example .env
   ```

   Substitua `SECRET_KEY` por uma chave local segura. O exemplo usa SQLite
   (`USE_SQLITE=TRUE`), então o PostgreSQL não é necessário para começar.

5. Aplique as migrações e inicie o servidor:

   ```bash
   python manage.py migrate
   python manage.py runserver
   ```

   Acesse <http://127.0.0.1:8000/>.

## PostgreSQL com Docker (opcional)

Edite `.env` com as credenciais locais desejadas e defina `USE_SQLITE=FALSE`.
Inicie o banco e aplique as migrações:

```bash
docker compose up -d db
python manage.py migrate
```

Para parar o banco sem remover os dados:

```bash
docker compose stop
```

## Dados de demonstração e administração

Para criar dados demonstrativos:

```bash
python manage.py seed
```

O comando é idempotente. As contas de demonstração usam a senha
`BuenasDemo2026!`:

| Usuário | Papel |
|---|---|
| `professora.ana` | Professora |
| `professor.carlos` | Professor |
| `aluna.maria` | Aluna |
| `aluno.joao` | Aluno |
| `aluna.julia` | Aluna |

Essas credenciais são somente para desenvolvimento e demonstração. Não as use
em produção.

Para criar um superusuário:

```bash
python manage.py createsuperuser
```

Além do e-mail, o comando solicitará uma matrícula institucional.

## Testes

Com o ambiente configurado, execute:

```bash
python manage.py test
```

## Documentação

- [Requisitos e casos de uso](docs/requisitos-e-casos-de-uso.md)
- [Protótipo de telas](docs/prototipo-telas.md)
- [Diagrama do banco de dados](docs/diagrama-banco-dados.drawio)

## Estrutura principal

```text
autenticacao/   Usuários, cadastro, login, perfis e autorização
core/           Página inicial por papel, matrículas e dados de demonstração
cursos/         Cursos, módulos, matérias, aulas, materiais e catálogo
docs/           Requisitos, casos de uso, protótipos e diagrama de dados
static/         CSS e JavaScript
templates/      Layouts e formulários compartilhados
```

## Equipe

- Gustavo Sousa Araújo
- Jean Lucas Bezerra de Oliveira
