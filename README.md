# Sistema da Biblioteca Escolar — Microsserviços, DevOps & Gerência de Configuração

Repositório oficial da solução desenvolvida para a **Atividade Integradora**, adotando a **Opção B (Dois Microsserviços)**. O projeto contempla arquitetura desacoplada em microsserviços, containerização via Docker, containers criados pelo Terraform na própria máquina, conferência com Ansible, práticas de DevSecOps, diagramas e histórico de commits incrementais simulando os papéis da equipe.

---

## 1. Arquitetura da Solução (Opção B)

A aplicação foi dividida em dois microsserviços independentes desenvolvidos em Python (FastAPI):
1. **`books-service` (Porta 8001):** Gerencia o acervo (cadastro, consulta, alteração, exclusão e listagem de livros).
2. **`loans-service` (Porta 8002):** Gerencia o fluxo de circulação (registro de empréstimos, devoluções, histórico e consulta de empréstimos ativos), comunicando-se com o serviço de livros.

### Diagrama de Arquitetura
![Arquitetura dos Microsserviços](docs/arquitetura.png)

### Diagrama de Infraestrutura e Provisionamento
![Infraestrutura Terraform e Ansible](docs/infraestrutura.png)

---

## 2. Estrutura do Repositório

```text
biblioteca-devops/
├── app/
│   ├── books/
│   │   ├── Dockerfile
│   │   ├── main.py
│   │   └── requirements.txt
│   └── loans/
│       ├── Dockerfile
│       ├── main.py
│       └── requirements.txt
├── terraform/
│   ├── main.tf
│   ├── variables.tf
│   └── outputs.tf
├── ansible/
│   ├── inventory.ini
│   └── instalar-biblioteca.yml
├── docker-compose.yml
├── docs/
│   ├── requisitos.md
│   ├── seguranca.md
│   ├── arquitetura.mmd
│   ├── arquitetura.png
│   ├── infraestrutura.mmd
│   └── infraestrutura.png
├── .gitignore
└── README.md
```

---

## 3. Como ligar e conferir

Tudo roda em containers no próprio computador. Nada é criado na nuvem.

Precisa de Docker ligado, Terraform 1.5 ou mais novo e, para a conferência, Ansible (no Windows, pelo WSL).

### Só com o Docker Compose

O caminho mais curto, na raiz do repositório:

```bash
docker compose up -d --build
```

- Livros: `http://localhost:8001/docs`
- Empréstimos: `http://localhost:8002/docs`

Para desligar: `docker compose down`.

### Com Terraform e Ansible

O Compose e o Terraform usam os mesmos nomes de container. Desligue um antes de ligar o outro.

1. Criar a rede, as imagens e os containers, no Linux ou no WSL:

   ```bash
   cd terraform
   terraform init
   terraform apply
   ```

   No Windows, pelo PowerShell, troque o último comando:

   ```powershell
   terraform apply -var "docker_host=npipe:////./pipe/docker_engine"
   ```

2. Conferir se os dois serviços responderam. Se um estiver fora do ar, o playbook termina com erro:

   ```bash
   cd ../ansible
   ansible-playbook -i inventory.ini instalar-biblioteca.yml
   ```

3. Apagar o que o Terraform criou:

   ```bash
   cd ../terraform
   terraform destroy
   ```

### Em dois computadores

Um roda livros e o outro roda empréstimos. Troque `IP_DOS_LIVROS` e `IP_DOS_EMPRESTIMOS` pelos endereços na rede local.

No computador dos livros:

```bash
terraform apply -var service_to_deploy=books
```

No dos empréstimos:

```bash
terraform apply -var service_to_deploy=loans -var books_service_url=http://IP_DOS_LIVROS:8001
```

Para conferir, de qualquer um dos dois:

```bash
ansible-playbook -i inventory.ini instalar-biblioteca.yml -e books_host=IP_DOS_LIVROS -e loans_host=IP_DOS_EMPRESTIMOS
```

---

## 4. Práticas de Segurança e DevSecOps

- **Confidencialidade:** Rede Docker própria para os dois serviços. As portas 8001 e 8002 ficam abertas na máquina, sem login: use só em rede de confiança.
- **Integridade:** Validação rígida de payloads de entrada com Pydantic e versionamento com rastreabilidade de commits.
- **Disponibilidade:** Reinício automático (`restart: always`) no Compose e conferência dos dois serviços com Ansible.

---

## 5. Histórico de Contribuições (Papéis da Equipe)

O desenvolvimento seguiu uma abordagem incremental com commits realizados cobrindo todos os papéis exigidos pela atividade:
- **Product Owner (PO):** Definição e priorização do Backlog da Opção B.
- **Analista de Requisitos:** Especificação funcional dos domínios de Livros e Empréstimos.
- **Scrum Master:** Organização da estrutura, diagramas e planejamento da entrega.
- **Desenvolvedor:** Implementação dos microsserviços em FastAPI, endpoints e Dockerfiles.
- **DevOps / DevSecOps:** Criação dos scripts Terraform, playbooks Ansible, compose e documentação de segurança.

## Confirmação de empréstimos

O serviço usa o catálogo por padrão. Para demonstrar apenas a lista em memória, inicie o serviço de empréstimos com `LOANS_DEMO=1`. Esse modo ignora o catálogo e não verifica a disponibilidade dos livros.

Em caso de HTTP 503 durante uma atualização, o catálogo pode ter recebido a mudança mesmo sem responder. Confira o identificador do livro e do empréstimo nos logs, consulte `GET /books/{id}` e compare com `GET /loans/active`. Antes de repetir, confirme com o operador se houve movimentação física e corrija a disponibilidade no catálogo se necessário. Uma devolução sem confirmação mantém o empréstimo ativo. A lista de demonstração é perdida ao reiniciar o serviço.

### Testes locais com Python 3.11

Em um ambiente virtual, na raiz, execute:

```bash
python -m pip install -r app/loans/requirements.txt
python -m compileall -q app
docker compose config --quiet
python -m unittest discover -s tests
```

A suíte simula o catálogo e não precisa de containers em execução.
