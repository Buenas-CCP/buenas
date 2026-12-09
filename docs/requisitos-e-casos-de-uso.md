# Requisitos e casos de uso — Buenas Connection

## Visão do produto

O Buenas Connection é uma plataforma de cursos online. Professores organizam
cursos, módulos, matérias, aulas e materiais didáticos; alunos exploram o
catálogo, matriculam-se e acessam o conteúdo das turmas em que estão inscritos.

## Atores

- **Visitante:** consulta o catálogo e cria uma conta.
- **Aluno:** atualiza o perfil, matricula-se em cursos e acessa aulas e materiais.
- **Professor:** cria e mantém os próprios cursos e módulos, além de gerenciar
  aulas e materiais das matérias que leciona.
- **Administrador:** mantém cursos, módulos e matérias pelo Django Admin.

## Requisitos funcionais

| Código | Requisito |
|---|---|
| RF-01 | O visitante pode consultar o catálogo e os detalhes dos cursos. |
| RF-02 | O visitante pode criar uma conta de aluno ou professor. |
| RF-03 | O usuário pode autenticar-se com usuário, e-mail ou matrícula institucional e encerrar a sessão. |
| RF-04 | O usuário pode atualizar o perfil e alterar a senha. |
| RF-05 | O professor pode criar, editar e excluir somente cursos sob sua responsabilidade. |
| RF-06 | O professor pode criar, editar e excluir módulos somente nos próprios cursos. |
| RF-07 | O professor pode criar, editar e excluir aulas das matérias que leciona. |
| RF-08 | O professor pode anexar, editar e excluir materiais das próprias aulas. |
| RF-09 | O aluno pode matricular-se uma única vez em cada curso. |
| RF-10 | O aluno matriculado pode consultar as matérias, aulas e materiais do curso. |
| RF-11 | O painel apresenta cursos e conteúdo de acordo com o papel do usuário. |
| RF-12 | O administrador pode manter cursos, módulos e matérias pelo Django Admin. |

## Requisitos não funcionais

- **RNF-01 — Segurança:** senhas são armazenadas com os hashers do Django; as áreas de
  professor e aluno exigem autenticação e autorização por papel e propriedade.
- **RNF-02 — Persistência:** os dados são persistidos pelo ORM do Django em SQLite
  para desenvolvimento ou PostgreSQL.
- **RNF-03 — Integridade:** restrições do banco impedem matrículas duplicadas e
  ordens repetidas dentro do mesmo curso, módulo ou matéria.
- **RNF-04 — Usabilidade:** formulários mostram erros junto aos campos e reutilizam
  os componentes visuais do sistema.
- **RNF-05 — Manutenibilidade:** regras de autorização ficam em mixins reutilizáveis
  e as operações principais têm testes automatizados.

## Diagrama de casos de uso

```mermaid
flowchart LR
    Visitante[Visitante]
    Aluno[Aluno]
    Professor[Professor]
    Admin[Administrador]

    subgraph Sistema["Buenas Connection"]
        Catalogo([Consultar catálogo e detalhes])
        Cadastro([Criar conta])
        Login([Entrar e sair])
        Perfil([Editar perfil e senha])
        Matricula([Matricular-se em curso])
        Conteudo([Acessar aulas e materiais])
        Cursos([Gerenciar próprios cursos])
        Modulos([Gerenciar módulos do curso])
        Aulas([Gerenciar aulas das matérias])
        Materiais([Gerenciar materiais])
        AdminCatalogo([Manter cursos, módulos e matérias])
        Painel([Consultar painel por papel])
    end

    Visitante --> Catalogo
    Visitante --> Cadastro
    Visitante --> Login
    Aluno --> Login
    Professor --> Login
    Aluno --> Perfil
    Professor --> Perfil
    Aluno --> Matricula
    Aluno --> Conteudo
    Aluno --> Painel
    Professor --> Cursos
    Professor --> Modulos
    Professor --> Aulas
    Professor --> Materiais
    Professor --> Painel
    Admin --> AdminCatalogo
    Admin --> Painel
```

## Regras de negócio principais

1. Cada conta tem o papel `aluno` ou `professor`.
2. O professor responsável por um curso é definido pelo sistema no momento da
   criação; não é um campo editável no formulário.
3. Um módulo pertence a um curso e sua ordem não pode se repetir dentro desse
   curso.
4. A matrícula é única por par aluno/curso.
5. O acesso às áreas privadas redireciona visitantes para o login e bloqueia
   usuários autenticados com papel ou propriedade incompatível.
