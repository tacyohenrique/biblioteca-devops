# Quadro Kanban - Sprint 1

Este quadro reflete o status das tarefas durante a Sprint 1, onde o foco foi estabelecer a base arquitetural e as funcionalidades principais do MVP (Microsserviços de Livros e Empréstimos).

## 📋 Backlog da Sprint (To Do)
Consulte as tarefas atuais no [quadro da Biblioteca](https://trello.com/b/qWoJGMix/biblioteca).

## 💻 Em Desenvolvimento (In Progress)
- [ ] Documentação da infraestrutura com Terraform

## 🔍 Em Testes (Testing)
- [ ] Comunicação entre microsserviços na rede local (PC 1 e PC 2) - *Validando latência*

## ✅ Concluído (Done)
- [x] Criação do microsserviço `books-service` (FastAPI)
- [x] Criação do microsserviço `loans-service` (FastAPI)
- [x] Dockerização dos microsserviços (Dockerfile e docker-compose)
- [x] Teste de ambiente distribuído em dois computadores separados
- [x] Configuração da comunicação HTTP entre `loans-service` e `books-service`
- [x] Devolução de livros com confirmação do catálogo
- [x] Testes automatizados dos serviços de empréstimos e livros
- [x] CI com testes e build das duas imagens
