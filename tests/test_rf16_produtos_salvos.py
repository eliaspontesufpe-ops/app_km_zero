"""RF16 — TA19–TA28: testes da API Flask com banco simulado."""
import sys
import unittest
from pathlib import Path
from unittest.mock import MagicMock, patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from backend import server


class TestRF16ProdutosSalvos(unittest.TestCase):
    def setUp(self):
        self.db = MagicMock()
        self.cur = self.db.cursor.return_value
        self.user = {'id': 7, 'nome': 'Comprador Teste'}
        self.client = server.app.test_client()
        self.headers = {'Authorization': 'Bearer token-teste'}
        p = patch.object(server, 'connection', return_value=self.db)
        self.connection = p.start()
        self.addCleanup(p.stop)
        p = patch.object(server, 'photo_url', return_value=None)
        p.start()
        self.addCleanup(p.stop)

    def salvar(self, produto):
        self.cur.fetchone.side_effect = [self.user, produto]
        return self.client.put('/api/favoritos/12', headers=self.headers)

    def listar(self, produtos, usuario=None):
        self.cur.fetchone.side_effect = [usuario or self.user]
        self.cur.fetchall.return_value = produtos
        return self.client.get('/api/favoritos', headers=self.headers)

    def test_ta19_salvar_produto(self):
        r = self.salvar({'id': 12})
        self.assertEqual(r.status_code, 200)
        self.assertEqual(r.get_json(), {'ok': True})
        sql, params = self.cur.execute.call_args.args
        self.assertIn('INSERT INTO favoritos', sql)
        self.assertEqual(params, (7, 12))
        self.db.commit.assert_called_once()

    def test_ta20_salvar_repetido(self):
        for _ in range(2):
            self.assertEqual(self.salvar({'id': 12}).status_code, 200)
            sql, params = self.cur.execute.call_args.args
            self.assertIn('ON DUPLICATE KEY UPDATE', sql)
            self.assertEqual(params, (7, 12))
        self.assertEqual(self.db.commit.call_count, 2)

    def test_ta21_produto_inexistente_ou_excluido(self):
        self.assertEqual(self.salvar(None).status_code, 404)
        self.assertIn('excluido_em IS NULL', self.cur.execute.call_args.args[0])
        self.db.commit.assert_not_called()
        self.assertFalse(any('INSERT' in c.args[0].upper() for c in self.cur.execute.call_args_list))

    def test_ta22_listar_produtos_salvos(self):
        r = self.listar([{'id': 12, 'nome': 'Bolo', 'disponivel_agora': 1}])
        self.assertEqual(r.status_code, 200)
        self.assertEqual(r.get_json()['favoritos'][0]['id'], 12)
        self.assertEqual(r.get_json()['favoritos'][0]['foto_url'], None)
        self.db.commit.assert_not_called()

    def test_ta23_lista_vazia(self):
        r = self.listar([])
        self.assertEqual(r.status_code, 200)
        self.assertEqual(r.get_json(), {'favoritos': []})

    def test_ta24_manter_produto_indisponivel(self):
        r = self.listar([{'id': 12, 'disponivel_agora': 0, 'excluido': 0}])
        self.assertEqual(r.status_code, 200)
        self.assertEqual(r.get_json()['favoritos'][0]['disponivel_agora'], 0)
        sql = self.cur.execute.call_args.args[0]
        self.assertIn('CASE WHEN v.vendendo=1 AND pr.disponivel=1', sql)
        self.assertIn('WHERE f.id_usuario=%s', sql)

    def test_ta25_remover_produto(self):
        self.cur.fetchone.return_value = self.user
        r = self.client.delete('/api/favoritos/12', headers=self.headers)
        self.assertEqual(r.status_code, 200)
        self.assertEqual(r.get_json(), {'ok': True})
        self.assertEqual(self.cur.execute.call_args.args, ('DELETE FROM favoritos WHERE id_usuario=%s AND id_produto=%s', (7, 12)))
        self.db.commit.assert_called_once()

    def test_ta26_listagem_vinculada_a_conta(self):
        for uid in (7, 8):
            r = self.listar([], {'id': uid})
            self.assertEqual(r.status_code, 200)
            sql, params = self.cur.execute.call_args.args
            self.assertIn('WHERE f.id_usuario=%s', sql)
            self.assertEqual(params, (*server.PONTOS_CAMPUS, uid))

    def test_ta27_remocao_vinculada_a_conta(self):
        self.cur.fetchone.return_value = {'id': 8}
        self.cur.rowcount = 0
        r = self.client.delete('/api/favoritos/12', headers=self.headers)
        self.assertEqual(r.status_code, 200)
        self.assertEqual(self.cur.execute.call_args.args[1], (8, 12))
        self.assertIn('WHERE id_usuario=%s AND id_produto=%s', self.cur.execute.call_args.args[0])

    def test_ta28_sem_autenticacao(self):
        for metodo, rota in [('GET', '/api/favoritos'), ('PUT', '/api/favoritos/12'), ('DELETE', '/api/favoritos/12')]:
            with self.subTest(metodo=metodo):
                self.assertEqual(self.client.open(rota, method=metodo).status_code, 401)
        self.connection.assert_not_called()


if __name__ == '__main__':
    unittest.main()
