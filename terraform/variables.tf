variable "service_to_deploy" {
  description = "Define qual microsserviço este PC vai rodar. Opções: 'books', 'loans' ou 'both'"
  type        = string
  default     = "both"
}

variable "docker_host" {
  description = "Endereço do Docker. Linux e WSL: o padrão. Windows: npipe:////./pipe/docker_engine"
  type        = string
  default     = "unix:///var/run/docker.sock"
}

variable "books_service_url" {
  description = "Onde o serviço de empréstimos encontra o de livros. Com dois computadores, use o IP do que roda livros."
  type        = string
  default     = "http://books-service:8001"
}
