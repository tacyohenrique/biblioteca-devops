# School library — Microservices, DevOps and configuration management

[Português](README.md) · **English**

Integration project using option B, two independent Python FastAPI services. The project includes Docker, Terraform, Ansible, DevSecOps practices, diagrams and incremental commits covering the team roles.

## Architecture

- `books-service` on port 8001 manages the catalog.
- `loans-service` on port 8002 records loans, returns, history and active loans and communicates with the catalog.

![Microservices architecture](docs/arquitetura.png)

![Terraform and Ansible infrastructure](docs/infraestrutura.png)

## Repository structure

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

## Setup and reproduction

### Provision cloud resources with Terraform

Terraform creates the VPC, restricted security groups and EC2 instances.

```bash
cd terraform
terraform init
terraform plan
terraform apply -auto-approve
```

### Configure the server with Ansible

Replace `YOUR_SERVER_IP` in `ansible/inventory.ini` with the EC2 public IP and run the playbook.

```bash
cd ../ansible
ansible-playbook -i inventory.ini instalar-biblioteca.yml
```

### Run locally with Docker Compose

```bash
cd ..
docker compose up -d --build
```

Swagger UI is available at `http://localhost:8001/docs` for books and `http://localhost:8002/docs` for loans.

### Reproduction and cleanup

Check idempotency and remove the lab environment:

```bash
cd terraform
terraform destroy -auto-approve
```

## DevSecOps

Docker bridge isolation and restricted security groups protect network access. Pydantic validates inputs, Git tracks changes, containers use `restart: always` and Ansible tasks are idempotent.

## Team roles

The backlog, requirements, diagrams, planning, service implementation, Dockerfiles, infrastructure automation and security documentation reflect the product owner, analyst, Scrum Master, developer and DevOps roles.

## Loan confirmation

The service uses the catalog by default. `LOANS_DEMO=1` enables an in-memory demonstration without availability checks. Restarting clears the demo list.

Send `book_id` and `usuario` to `POST /loans`. The service assigns the loan number. A reused number supplied by a client returns HTTP 409 before any catalog call. The catalog rejects deletion of a borrowed book. A missing book (404) on return closes the loan and logs the incident.

An HTTP 503 during an update can mean the catalog accepted the change but did not respond. Check the book and loan identifiers in logs, compare `GET /books/{id}` with `GET /loans/active`, confirm physical movement with the operator and reconcile availability before retrying. An unconfirmed return leaves the loan active.

### Local tests with Python 3.11

From the root in a virtual environment:

```bash
python -m pip install -r app/books/requirements.txt -r app/loans/requirements.txt httpx2==2.18.4
python -m compileall -q app
docker compose config --quiet
python -m unittest discover -s tests
```

The suite mocks the catalog and needs no running containers.

[Public Trello board](https://trello.com/b/xEWQ6iko)
