import unittest
from copy import deepcopy
from unittest.mock import patch

from fastapi.testclient import TestClient

from app.books import main as books
from app.loans import main as loans


class Catalogo(unittest.TestCase):
    def setUp(self):
        self.enterContext(patch.object(books, "fake_db_books", deepcopy(books.fake_db_books)))
        self.client = self.enterContext(TestClient(books.app))
        self.loans = self.enterContext(TestClient(loans.app))
        self.dados = {"id": 3, "titulo": "Livro", "autor": "Autora", "categoria": "Romance", "ano": 2020}

    def test_cadastro_consulta_edicao_exclusao(self):
        self.assertEqual(self.client.post("/books", json=self.dados).status_code, 201)
        self.assertEqual(self.client.get("/books/3").json(), {**self.dados, "disponivel": True})
        self.assertEqual(self.client.put("/books/3", json={"titulo": "  Outro livro  "}).json()["titulo"], "Outro livro")
        self.assertEqual(self.client.delete("/books/3").status_code, 204)
        self.assertEqual(self.client.get("/books/3").status_code, 404)

    def test_livro_emprestado_nao_pode_ser_apagado(self):
        self.assertEqual(self.client.put("/books/1", json={"disponivel": False}).status_code, 200)
        self.assertEqual(self.client.delete("/books/1").status_code, 409)
        self.assertFalse(self.client.get("/books/1").json()["disponivel"])

    def test_dados_invalidos(self):
        for campo, valor in [
            ("titulo", "  "), ("autor", ""), ("categoria", " "), ("id", -1), ("ano", -1), ("ano", 99999)
        ]:
            with self.subTest(campo=campo, valor=valor):
                resposta = self.client.post("/books", json={**self.dados, campo: valor})
                self.assertEqual(resposta.status_code, 422)
                if campo != "id":
                    self.assertEqual(self.client.put("/books/1", json={campo: valor}).status_code, 422)
        self.assertEqual(self.client.get("/books/-1").status_code, 422)
        for dados in [{"usuario": " ", "book_id": 1}, {"usuario": "Teste", "book_id": -1},
                      {"usuario": "Teste", "book_id": 1, "id": -1}]:
            self.assertEqual(self.loans.post("/loans", json=dados).status_code, 422)
        self.assertEqual(self.loans.post("/loans/-1/return").status_code, 422)
