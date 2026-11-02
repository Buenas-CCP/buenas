# Buenas Connection

Plataforma de cursos online desenvolvida com Django, HTML, CSS e JavaScript.

O projeto tem como objetivo conectar professores e alunos em um ambiente de aprendizagem, permitindo a publicação de cursos, aulas e materiais didáticos.

A plataforma também contará com recursos de Inteligência Artificial, incluindo transcrição de videoaulas e um sistema de RAG para que os alunos possam fazer perguntas sobre o conteúdo das aulas.

## Tecnologias

- Python
- Django
- HTML
- CSS
- JavaScript
- PostgreSQL
- pgvector
- Docker
- Inteligência Artificial / RAG

## Configuração do ambiente

As configurações sensíveis e de execução são lidas do arquivo `.env`. Crie o arquivo a partir do exemplo e substitua os valores de demonstração:

```bash
cp .env.example .env
```

Defina uma chave secreta própria em `SECRET_KEY`. Em ambientes de produção, use `DEBUG=False` e informe os domínios permitidos em `ALLOWED_HOSTS`, separados por vírgulas:

```env
SECRET_KEY=sua-chave-secreta
DEBUG=False
ALLOWED_HOSTS=exemplo.com,www.exemplo.com
```

Popular o banco com dados de demonstração

Para facilitar o desenvolvimento e a apresentação do Buenas Connection, o projeto possui um comando que cria usuários de demonstração, cursos, aulas, materiais e matrículas.

Executar

Com o ambiente virtual ativado e as dependências instaladas, execute na raiz do projeto:

python manage.py migrate
python manage.py seed

O comando pode ser executado novamente sem duplicar os registros de demonstração.

Contas de teste

Usuário

Papel

professora.ana

Professora

professor.carlos

Professor

aluna.maria

Aluna

aluno.joao

Aluno

aluna.julia

Aluna

Senha inicial das contas criadas pelo seed: BuenasDemo2026!

Essas contas são destinadas exclusivamente ao desenvolvimento e à demonstração. Não utilize a senha de teste em ambientes de produção.
## Banco de dados (PostgreSQL com Docker)

Pré-requisito: Docker Desktop instalado e aberto.

1. Copie o arquivo de variáveis e ajuste a senha:
```bash
   cp .env.example .env
```
2. Suba o banco:
```bash
   docker compose up -d
```
3. Aplique as migrations e crie um superusuário:
```bash
   python manage.py migrate
   python manage.py createsuperuser
```

Para parar o banco: `docker compose stop` (os dados são mantidos).
Para apagar o banco e os dados: `docker compose down -v`.

## Equipe

- Gustavo Sousa Araújo
- Jean Lucas Bezerra de Oliveira
<img width="1418" height="620" alt="Captura de tela de 2026-10-15 17-56-53" src="https://github.com/user-attachments/assets/ea776ff7-d0ac-489d-99c5-a5a1f0dfb282" />
<img width="1418" height="620" alt="Captura de tela de 2026-10-15 17-57-37" src="https://github.com/user-attachments/assets/208f6837-5572-4e0d-ba14-87e3caa46c9a" />
<img width="1418" height="620" alt="Captura de tela de 2026-10-15 17-57-56" src="https://github.com/user-attachments/assets/e3e537c6-03d3-4e9e-b8c7-03336be9d3a1" />
<img width="1418" height="620" alt="Captura de tela de 2026-10-15 17-58-15" src="https://github.com/user-attachments/assets/8b8b8b8b-8b8b-8b8b-8b8b-8b8b8b8b8b8b" />


## Diagrama Entidade-Relacionamento

O diagrama abaixo representa a estrutura atual do banco de dados do Buenas Connection.

```mermaid
erDiagram
    USUARIO ||--o{ CURSO : "cria como professor"
    CURSO ||--o{ MODULO : "possui"
    MODULO ||--o{ AULA : "contém"
    AULA ||--o{ MATERIAL : "possui"

    USUARIO {
        int id PK
        string username
        string email
        string password
        string papel
    }

    CURSO {
        int id PK
        string titulo
        text descricao
        string turno
        string modalidade
        int carga_horaria
        int professor_id FK
        datetime criado_em
    }

    MODULO {
        int id PK
        int curso_id FK
        string titulo
        text descricao
        int ordem
    }

    AULA {
        int id PK
        int modulo_id FK
        string titulo
        text conteudo
        int ordem
    }

    MATERIAL {
        int id PK
        int aula_id FK
        string titulo
        string arquivo
        datetime data_criacao
    }