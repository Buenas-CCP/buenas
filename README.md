# Buenas Connection

Plataforma de cursos online desenvolvida com Django, HTML, CSS, JavaScript e PostgreSQL. O projeto busca conectar professores e alunos em um ambiente de aprendizagem, permitindo a criação e a organização de cursos, módulos, aulas e materiais didáticos.

> **Status do projeto:** este README documenta as estruturas e configurações identificadas nos arquivos compartilhados. Recursos de Inteligência Artificial, transcrição de videoaulas, RAG e pgvector são apresentados como planejados, não como funcionalidades já implementadas.

## Sumário

- [Funcionalidades e estrutura atual](#funcionalidades-e-estrutura-atual)
- [Tecnologias](#tecnologias)
- [Estrutura do projeto](#estrutura-do-projeto)
- [Configuração do ambiente](#configuração-do-ambiente)
- [Banco de dados com Docker](#banco-de-dados-com-docker)
- [Executar o projeto](#executar-o-projeto)
- [Dados de demonstração](#dados-de-demonstração)
- [Diagrama do banco de dados](#diagrama-do-banco-de-dados)
- [Telas do sistema](#telas-do-sistema)
- [Equipe](#equipe)

## Funcionalidades e estrutura atual

Com base nos modelos Django enviados, a estrutura de dados contempla:

- Usuários com papéis de professor e aluno.
- Cursos associados a um professor.
- Módulos organizados dentro de cursos.
- Aulas organizadas dentro de módulos.
- Materiais associados às aulas.

## Tecnologias

### Utilizadas na estrutura atual

- Python
- Django
- Bootstrap 5 (interface responsiva)
- HTML
- CSS
- JavaScript
- PostgreSQL
- Docker e Docker Compose
- `python-dotenv` para leitura de variáveis de ambiente

O Bootstrap 5.3.9 é carregado pelo CDN oficial jsDelivr; a interface completa
depende de conexão à internet para carregar a biblioteca.

### Planejadas

- Inteligência Artificial
- Transcrição automática de videoaulas
- RAG (Retrieval-Augmented Generation) para perguntas e respostas sobre o conteúdo das aulas
- pgvector para armazenamento e busca vetorial

## Estrutura do projeto

Abaixo está uma visão resumida dos aplicativos identificados nos arquivos enviados. A árvore completa pode ser atualizada conforme a organização real do repositório.

```text
buenas/
├── autenticacao/
│   ├── models.py
│   └── templates/
├── core/
│   └── models.py
├── cursos/
│   └── models.py
├── templates/
├── boas/                 # pacote de configuração do projeto (ajuste ao nome real, se diferente)
├── manage.py
├── requirements.txt
├── docker-compose.yml
└── .env.example
```

### Aplicativos

- **autenticacao:** modelo de usuário personalizado, com os papéis Professor e Aluno.
- **cursos:** modelos de Curso, Modulo, Aula e Material.
- **core:** aplicativo central do projeto. O `core/models.py` enviado não declara modelos próprios.

## Configuração do ambiente

### Pré-requisitos

- Python 3.10 ou compatível com as dependências do projeto
- Git
- Docker e Docker Compose (para executar o PostgreSQL em contêiner)

### 1. Clonar o repositório

```bash
git clone https://github.com/Buenas-CCP/buenas.git
cd buenas
```

### 2. Criar e ativar o ambiente virtual

Linux:

```bash
python3 -m venv venv
source venv/bin/activate
```

Windows (PowerShell):

```powershell
py -m venv venv
.\venv\Scripts\Activate.ps1
```

### 3. Instalar as dependências

```bash
pip install -r requirements.txt
```

### 4. Configurar as variáveis de ambiente

Crie seu arquivo `.env` a partir do exemplo:

```bash
cp .env.example .env
```

Edite o `.env` e preencha os valores necessários. Exemplo de configuração para desenvolvimento local:

```env
SECRET_KEY=gere-uma-chave-local
DEBUG=True
ALLOWED_HOSTS=127.0.0.1,localhost

POSTGRES_DB=buenas
POSTGRES_USER=buenas
POSTGRES_PASSWORD=defina-uma-senha-local
POSTGRES_HOST=localhost
POSTGRES_PORT=5432
```

O arquivo `.env` contém configurações locais e não deve ser enviado ao repositório. Em produção, use uma `SECRET_KEY` segura, `DEBUG=False`, hosts autorizados e credenciais próprias.

## Banco de dados com Docker

O `docker-compose.yml` fornecido configura um serviço PostgreSQL e um volume persistente para os dados.

Com o Docker em execução, inicie o banco:

```bash
docker compose up -d db
```

Verifique o estado do contêiner:

```bash
docker compose ps
```

> **Atenção à porta 5432:** se já existir um PostgreSQL instalado e ativo na máquina, ele poderá ocupar essa porta e impedir a inicialização do contêiner. Nesse caso, pare o serviço local ou configure uma porta externa diferente no `docker-compose.yml` e ajuste `POSTGRES_PORT` no `.env`.

Para parar o contêiner sem apagar os dados:

```bash
docker compose stop
```

Para remover os contêineres e a rede:

```bash
docker compose down
```

> `docker compose down -v` também remove o volume do banco e apaga os dados persistidos. Use somente se realmente quiser reiniciar o banco do zero.

## Executar o projeto

Com o ambiente virtual ativado, as dependências instaladas e o PostgreSQL disponível:

```bash
python manage.py migrate
python manage.py runserver
```

Acesse no navegador:

```text
http://127.0.0.1:8000/
```

Para criar um usuário administrador do Django:

```bash
python manage.py createsuperuser
```

## Dados de demonstração

O projeto disponibiliza o comando `seed` para popular o banco com registros de demonstração. Com o ambiente configurado, execute:

```bash
python manage.py migrate
python manage.py seed
```

O comando foi descrito no README anterior como idempotente, podendo ser executado novamente sem duplicar os registros de demonstração.

### Contas de teste

| Usuário | Papel |
|---|---|
| `professora.ana` | Professora |
| `professor.carlos` | Professor |
| `aluna.maria` | Aluna |
| `aluno.joao` | Aluno |
| `aluna.julia` | Aluna |

**Senha inicial das contas criadas pelo seed:** `BuenasDemo2026!`

Essas contas são destinadas exclusivamente ao desenvolvimento e à demonstração. Não utilize a senha de teste em ambientes de produção.

## Diagrama do banco de dados

O diagrama editável do modelo de dados está no arquivo [`docs/diagrama-banco-dados.drawio`](docs/diagrama-banco-dados.drawio). Abra-o no [diagrams.net (draw.io)](https://app.diagrams.net/) para visualizar ou editar.

O diagrama representa somente os modelos presentes nos arquivos enviados: `Usuario`, `Curso`, `Modulo`, `Aula` e `Material`. O `core/models.py` compartilhado não declara entidades. O modelo `Usuario` herda os campos padrão de `AbstractUser`; o diagrama destaca os campos mais relevantes e o campo personalizado `papel`.

## Telas do sistema

As capturas antigas foram retiradas desta versão porque, segundo a revisão do projeto, não representam mais o estágio atual da aplicação.

Adicione aqui novas capturas feitas na versão atual do sistema. Recomenda-se salvar as imagens em `docs/screenshots/` e incorporá-las com caminhos relativos, por exemplo:

```markdown
![Página inicial](docs/screenshots/pagina-inicial.png)
```

## Equipe

- Gustavo Sousa Araújo
- Jean Lucas Bezerra de Oliveira
