# Documentação de Segurança e Práticas DevSecOps

## 1. Medidas de Segurança Aplicadas
Em conformidade com os requisitos de DevSecOps, o projeto adota as seguintes práticas de segurança:
- **Variáveis de Ambiente:** Credenciais e URLs de microsserviços não são hardcoded; utilizam variáveis injetadas via Docker Compose e ambiente de execução.
- **Princípio do Menor Privilégio:** Os containers rodam em imagens mínimas (`python:3.11-slim`) e expõem exclusivamente as portas estritamente necessárias (8001 para livros e 8002 para empréstimos).
- **Validação de Entrada:** Todas as requisições de entrada nas APIs são validadas de forma estrita utilizando Pydantic schemas, prevenindo injeções e payloads inválidos.
- **Gestão de Segredos e `.gitignore`:** Arquivos sensíveis e de configuração local (`.env`, chaves SSH privadas, diretórios `.terraform`) são ignorados pelo Git (`.gitignore`).

## 2. Tríade da Segurança da Informação
- **Confidencialidade:** Os dois serviços conversam por uma rede Docker própria. As portas 8001 e 8002 ficam publicadas na máquina e as APIs não pedem login, então o laboratório só deve rodar em rede de confiança. Não há nuvem nem Security Group.
- **Integridade:** Assegurada por validações rígidas nos esquemas Pydantic e controle de versionamento estrito no Git, onde qualquer alteração no código requer rastreabilidade de commits.
- **Disponibilidade:** O Compose reinicia os containers que caírem (`restart: always`), o Terraform recria o ambiente e o Ansible termina com erro se um dos serviços não responder. Os dados ficam na memória e se perdem ao reiniciar.
