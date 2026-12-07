"""RF15 — testes automatizados TA07–TA18, sem acesso ao TiDB ou Render."""
import sys
import unittest
from pathlib import Path
from decimal import Decimal
from unittest.mock import MagicMock, patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from backend import server


class TestRF15AvaliacaoVendedores(unittest.TestCase):
    def setUp(self):
        self.db = MagicMock()
        self.cur = self.db.cursor.return_value
        self.user = {'id': 7, 'nome': 'Comprador Teste'}
        self.order = {'id_comprador': 7, 'status': 'CONCLUIDO'}
        self.client = server.app.test_client()
        self.headers = {'Authorization': 'Bearer token-teste'}
        p = patch.object(server, 'connection', return_value=self.db)
        self.connection = p.start()
        self.addCleanup(p.stop)

    def avaliar(self, dados, pedido=None):
        self.cur.fetchone.side_effect = [self.user, self.order if pedido is None else pedido]
        return self.client.post('/api/pedidos/12/avaliacao', json=dados, headers=self.headers)

    def sem_gravacao(self):
        self.db.commit.assert_not_called()
        self.assertFalse(any('INSERT' in c.args[0].upper() for c in self.cur.execute.call_args_list))

    def test_ta07_avaliar_compra_concluida(self):
        r = self.avaliar({'nota': 5, 'comentario': 'Muito bom'})
        self.assertEqual(r.status_code, 201)
        self.assertEqual(r.get_json(), {'ok': True, 'nota': 5})
        self.assertEqual(self.cur.execute.call_args.args[1], (12, 7, 5, 'Muito bom'))
        self.assertIn('INSERT INTO avaliacoes_pedidos', self.cur.execute.call_args.args[0])
        self.db.commit.assert_called_once()

    def test_ta08_compra_nao_concluida(self):
        for estado in ('INICIADO', 'ENCAMINHAMENTO_TENTADO', 'ATENDIDO', 'CANCELADO'):
            with self.subTest(estado=estado):
                self.assertEqual(self.avaliar({'nota': 4}, {'id_comprador': 7, 'status': estado}).status_code, 409)
        self.sem_gravacao()

    def test_ta09_avaliacao_duplicada(self):
        def executar(sql, *args):
            if 'INSERT INTO avaliacoes_pedidos' in sql:
                raise server.mysql.connector.IntegrityError('Duplicado')
        self.cur.execute.side_effect = executar
        self.assertEqual(self.avaliar({'nota': 5}).status_code, 409)
        self.db.rollback.assert_called_once()
        self.db.commit.assert_not_called()

    def test_ta10_outro_comprador(self):
        self.assertEqual(self.avaliar({'nota': 5}, {'id_comprador': 8, 'status': 'CONCLUIDO'}).status_code, 404)
        self.sem_gravacao()

    def test_ta11_nota_fora_do_intervalo(self):
        for nota in (-1, 0, 6):
            with self.subTest(nota=nota):
                self.assertEqual(self.avaliar({'nota': nota}).status_code, 400)
        self.sem_gravacao()

    def test_ta12_nota_nao_inteira(self):
        for nota in (4.5, 5.0, True, '5', None):
            with self.subTest(nota=nota):
                self.assertEqual(self.avaliar({'nota': nota}).status_code, 400)
        self.sem_gravacao()

    def test_ta13_comentario_opcional(self):
        self.assertEqual(self.avaliar({'nota': 1}).status_code, 201)
        self.assertEqual(self.cur.execute.call_args.args[1], (12, 7, 1, ''))
        self.db.commit.assert_called_once()

    def test_ta14_comentario_longo(self):
        self.assertEqual(self.avaliar({'nota': 5, 'comentario': 'a' * 501}).status_code, 400)
        self.sem_gravacao()

    def consultar(self, resultado):
        self.cur.fetchone.side_effect = [self.user, {'id_usuario': 9}, resultado]
        return self.client.get('/api/vendedores/9/avaliacao', headers=self.headers)

    def test_ta15_media_avaliacoes(self):
        r = self.consultar({'media_avaliacoes': Decimal('4.6667'), 'total_avaliacoes': 3})
        self.assertEqual(r.status_code, 200)
        self.assertEqual(r.get_json(), {'vendedor_id': 9, 'media_avaliacoes': 4.7, 'total_avaliacoes': 3})
        sql, params = self.cur.execute.call_args.args
        for trecho in ('AVG(a.nota)', 'COUNT(*)', "p.status='CONCLUIDO'", 'a.id_comprador=p.id_comprador', 'a.nota BETWEEN 1 AND 5'):
            self.assertIn(trecho, sql)
        self.assertEqual(params, (9,))

    def test_ta16_sem_avaliacoes(self):
        r = self.consultar({'media_avaliacoes': None, 'total_avaliacoes': 0})
        self.assertEqual(r.status_code, 200)
        self.assertEqual(r.get_json(), {'vendedor_id': 9, 'media_avaliacoes': None, 'total_avaliacoes': 0})

    def test_ta17_sem_autenticacao(self):
        self.assertEqual(self.client.post('/api/pedidos/12/avaliacao', json={'nota': 5}).status_code, 401)
        self.assertEqual(self.client.get('/api/vendedores/9/avaliacao').status_code, 401)
        self.connection.assert_not_called()

    def test_ta18_vendedor_inexistente(self):
        self.cur.fetchone.side_effect = [self.user, None]
        self.assertEqual(self.client.get('/api/vendedores/9/avaliacao', headers=self.headers).status_code, 404)
        self.sem_gravacao()


if __name__ == '__main__':
    unittest.main()
