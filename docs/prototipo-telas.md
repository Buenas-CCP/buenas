# Protótipo de telas — Buenas Connection

Protótipos textuais de baixa fidelidade para documentar hierarquia e navegação.
As telas implementadas reutilizam o cabeçalho, navegação, cartões, botões e
formulários do layout comum.

## Página inicial pública

```text
+------------------------------------------------------+
| Buenas Connection                 Entrar | Criar conta|
+------------------------------------------------------+
| Aprenda no seu ritmo                                 |
| Cursos online organizados por professores.          |
| [Explorar cursos]          [Criar conta]             |
+------------------------------------------------------+
| Cursos em destaque                                  |
| +----------------+  +----------------+  +----------+ |
| | Curso          |  | Curso          |  | Curso    | |
| | descrição      |  | descrição      |  | descrição| |
| | [Ver detalhes] |  | [Ver detalhes] |  | [Detalhes]| |
| +----------------+  +----------------+  +----------+ |
+------------------------------------------------------+
```

Implementação: [`core/home.html`](../core/templates/core/home.html).

## Painel do professor

```text
+------------------------------------------------------+
| Navegação                                             |
+------------------------------------------------------+
| Olá, professor       [Novo curso] [Minhas matérias]  |
+------------------------------------------------------+
| Cursos sob minha responsabilidade                    |
| +----------------------+  +----------------------+   |
| | Curso                |  | Curso                |   |
| | matrículas           |  | matrículas           |   |
| | [Abrir] [Editar]     |  | [Abrir] [Editar]     |   |
| +----------------------+  +----------------------+   |
+------------------------------------------------------+
| Matérias que leciono                                 |
| Matéria | total de aulas | [Gerenciar aulas]         |
+------------------------------------------------------+
```

Implementação: [`home_professor.html`](../core/templates/core/home_professor.html).

## Painel do aluno

```text
+------------------------------------------------------+
| Navegação                                             |
+------------------------------------------------------+
| Olá, aluno                    [Explorar cursos]     |
+------------------------------------------------------+
| Cursos em andamento                                  |
| Curso | professor | data da matrícula | [Abrir curso]|
+------------------------------------------------------+
| Cursos para você                                     |
| Curso | descrição curta | [Conhecer curso]           |
+------------------------------------------------------+
```

Implementação: [`home_aluno.html`](../core/templates/core/home_aluno.html).

## Detalhe do curso

```text
+------------------------------------------------------+
| Nome do curso                           [Editar]*   |
| descrição                                           |
| carga horária | turno | modalidade                  |
| [Matricular-se]**  [Adicionar módulo]*               |
+------------------------------------------------------+
| Módulos                                              |
| v Módulo 1                         [Editar módulo]* |
|   Matérias, professor e aulas                       |
| v Módulo 2                         [Editar módulo]* |
+------------------------------------------------------+
```

`*` Ações visíveis ao professor responsável. `**` Ação visível ao aluno ainda
não matriculado.

Implementação: [`detalhe_curso.html`](../cursos/templates/cursos/detalhe_curso.html).

## Cadastro e autenticação

```text
+--------------------------------------+
| Crie sua conta                       |
| Nome                                 |
| Usuário                              |
| E-mail                               |
| Eu sou: aluno / professor            |
| Senha                                |
| Confirmar senha                      |
| [Criar conta]                        |
| Já tem conta? Entrar                 |
+--------------------------------------+
```

Os erros de validação aparecem junto ao campo correspondente. Implementação:
[`cadastro.html`](../autenticacao/templates/autenticacao/cadastro.html) e
[`login.html`](../autenticacao/templates/autenticacao/login.html).
