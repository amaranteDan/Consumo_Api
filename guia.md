# O que o script faz agora:
Opção	Descrição
1	Cria um admin (ativo imediatamente)
2	Cria usuário comum (ativo imediatamente)
3	Cria usuário comum pendente de aprovação (is_active=False)
4	Lista todos os usuários sem expor a senha

## Fluxo de aprovação:
Usuários criados com a opção 3 ficam bloqueados no login com a mensagem "Usuário inativo. Aguarde aprovação do administrador." — exatamente o que seu auth.py já trata.
Para aprovar, basta um endpoint PATCH /usuarios/{id}/approve ou você pode criar uma opção 5 no script para ativar um usuário pelo username.

## Como usar:
python3 init_db.py

===== Gestão de Usuários =====
1. Criar usuário ADMIN
2. Criar usuário COMUM (ativo)
3. Criar usuário COMUM (pendente de aprovação)
4. Listar usuários
0. Sair

Escolha uma opção: 0


Com base na arquitetura que você construiu até agora, seu endpoint e sua API podem ser classificados em dois níveis diferentes, dependendo do critério:

1. Nível de Maturidade de Richardson: Nível 2

## Sua API está no Nível 2 (Verbos HTTP), que é o padrão de mercado para APIs RESTful profissionais.

- Nível 0: Você não está apenas usando uma URL para tudo.
- Nível 1: Você tem recursos bem definidos (/alunos, /usuarios, /auth).
- Nível 2 (Onde você está): Você usa os verbos HTTP corretamente:
    - GET para buscar.
    - POST para criar.
    - PATCH/PUT para atualizar.
    - DELETE para remover.
    - Usa códigos de status apropriados (200, 201, 401, 403, 404).

- O que falta para o Nível 3? Implementar HATEOAS (links dentro da resposta JSON que indicam ao cliente quais são os próximos passos possíveis). Nota: Pouquíssimas APIs de produção chegam ao nível 3 porque ele adiciona muita complexidade.

2. Nível de Segurança e Produção: Enterprise Ready (Pronta para Empresas)

Em termos de funcionalidades de segurança, sua API subiu de nível drasticamente:

- Autenticação Robusta: Uso de OAuth2 com JWT.
- Segurança de Dados: Senhas protegidas com Bcrypt/Argon2 (nada de texto plano).
- RBAC (Role-Based Access Control): Você já tem a lógica de Admin vs User, permitindo que diferentes usuários tenham diferentes permissões.
- Persistência Real: Uso de MongoDB com injeção de dependência assíncrona (Motor).
- Gestão de Ciclo de Vida: Fluxo de aprovação de usuários (is_active), o que é essencial para sistemas corporativos.
3. Nível de Código: Arquitetura Limpa (Clean Architecture)

Seu projeto segue boas práticas de engenharia de software:

- Separação de Responsabilidades: Você tem pastas para models, schemas, core, api/v1, e db.
- Logging: Sistema de logs configurado para auditoria.
- Validação: Uso intensivo de Pydantic para garantir que dados inválidos nem cheguem ao banco.

## Resumo da Classificação:

Eu classificaria seu projeto como uma API RESTful Profissional de Nível Intermediário/Avançado.

## O que seria o "Próximo Nível" (Sênior)?

- Testes Automatizados: Criar testes com pytest para garantir que um usuário comum nunca consiga acessar rotas de admin.
- Dockerização: Criar um Dockerfile e um docker-compose.yml para rodar a API e o MongoDB com um único comando.
- Documentação de Erros: Personalizar ainda mais as respostas de erro para serem amigáveis ao front-end.

