"""Testes unitários de RF05 — cadastro e gerenciamento de produtos.

Organização esperada no repositório:
    backend/server.py
    tests/test_rf05_produtos.py

Execução, na raiz do repositório:
    python -m unittest discover -s tests -p 'test_rf05_produtos.py' -v

Os testes usam mocks e NÃO acessam o banco TiDB Cloud ou o Render.
"""

import sys
import unittest
from pathlib import Path
from unittest.mock import MagicMock

# Permite importar backend/server.py quando o teste é executado pela raiz.
RAIZ = Path(__file__).resolve().parents[1]
if str(RAIZ) not in sys.path:
    sys.path.insert(0, str(RAIZ))

from backend import server
from flask import g


class TestRF05Produtos(unittest.TestCase):
    """Valida a lógica das rotas de produtos com autenticação já simulada."""

    def setUp(self):
        self.app = server.app
        self.db = MagicMock()
        self.cursor = self.db.cursor.return_value
        self.cursor.lastrowid = 42

    def executar(self, funcao, dados, *args, metodo='POST'):
        """Cria contexto HTTP e injeta usuário/banco falsos."""
        with self.app.test_request_context('/api/produtos', method=metodo, json=dados):
            g.user = {'id': 7, 'nome': 'Vendedora Teste'}
            g.db = self.db
            resposta, status = funcao.__wrapped__(*args)
            return resposta.get_json(), status

    def test_ta01_cadastrar_produto_valido(self):
        """TA01: dados válidos geram INSERT e confirmação de cadastro."""
        dados, status = self.executar(server.add_product, {
            'nome': 'Bolo de chocolate',
            'descricao': 'Fatia de bolo',
            'preco_centavos': 500,
        })
        self.assertEqual(status, 201)
        self.assertEqual(dados['id'], 42)
        self.cursor.execute.assert_called_once_with(
            'INSERT INTO produtos (id_vendedor,nome,descricao,preco_centavos) VALUES (%s,%s,%s,%s)',
            (7, 'Bolo de chocolate', 'Fatia de bolo', 500),
        )
        self.db.commit.assert_called_once()

    def test_ta02_rejeitar_preco_invalido(self):
        """TA02: preço não numérico deve ser rejeitado sem INSERT."""
        dados, status = self.executar(server.add_product, {
            'nome': 'Suco', 'descricao': 'Copo de suco', 'preco_centavos': 'abc'
        })
        self.assertEqual(status, 400)
        self.assertEqual(dados['erro'], 'Preço inválido.')
        self.cursor.execute.assert_not_called()
        self.db.commit.assert_not_called()

    def test_ta03_rejeitar_nome_vazio(self):
        """TA03: nome vazio não pode gerar produto."""
        dados, status = self.executar(server.add_product, {
            'nome': '   ', 'descricao': 'Produto sem nome', 'preco_centavos': 500
        })
        self.assertEqual(status, 400)
        self.assertEqual(dados['erro'], 'Confira nome e preço.')
        self.cursor.execute.assert_not_called()
        self.db.commit.assert_not_called()

    def test_ta04_editar_produto_proprio(self):
        """TA04: alterações válidas em produto próprio são persistidas."""
        self.cursor.fetchone.return_value = {
            'id': 12, 'nome': 'Bolo', 'descricao': 'Fatia',
            'preco_centavos': 500, 'disponivel': 1,
        }
        dados, status = self.executar(server.edit_product, {
            'nome': 'Bolo de cenoura', 'preco_centavos': 600
        }, 12, metodo='PATCH')
        self.assertEqual(status, 200)
        self.assertTrue(dados['ok'])
        self.cursor.execute.assert_any_call(
            'UPDATE produtos SET nome=%s,descricao=%s,preco_centavos=%s,disponivel=%s WHERE id=%s',
            ('Bolo de cenoura', 'Fatia', 600, 1, 12),
        )
        self.db.commit.assert_called_once()

    def test_ta05_pausar_produto(self):
        """TA05: pausar define disponivel=0 em produto próprio."""
        self.cursor.fetchone.return_value = {
            'id': 12, 'nome': 'Bolo', 'descricao': 'Fatia',
            'preco_centavos': 500, 'disponivel': 1,
        }
        dados, status = self.executar(server.edit_product, {
            'disponivel': False
        }, 12, metodo='PATCH')
        self.assertEqual(status, 200)
        self.assertTrue(dados['ok'])
        self.cursor.execute.assert_any_call(
            'UPDATE produtos SET nome=%s,descricao=%s,preco_centavos=%s,disponivel=%s WHERE id=%s',
            ('Bolo', 'Fatia', 500, 0, 12),
        )
        self.db.commit.assert_called_once()

    def test_ta06_excluir_produto_desativando_oferta(self):
        """TA06: a exclusão lógica oculta o produto do vendedor preservando pedidos."""
        self.cursor.rowcount = 1
        dados, status = self.executar(server.delete_product, {}, 12, metodo='DELETE')
        self.assertEqual(status, 200)
        self.assertTrue(dados['ok'])
        self.cursor.execute.assert_called_once_with(
            'UPDATE produtos SET disponivel=0,excluido_em=UTC_TIMESTAMP()\n        WHERE id=%s AND id_vendedor=%s AND excluido_em IS NULL',
            (12, 7),
        )
        self.db.commit.assert_called_once()


if __name__ == '__main__':
    unittest.main(verbosity=2)
