"""RF17 — TA29–TA42: testes da API Flask com banco simulado."""
import sys
import unittest
from pathlib import Path
from unittest.mock import MagicMock, patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from backend import server


class TestRF17Chat(unittest.TestCase):
    def setUp(self):
        self.db = MagicMock()
        self.cur = self.db.cursor.return_value
        self.client = server.app.test_client()
        self.headers = {'Authorization': 'Bearer token-teste'}
        p = patch.object(server, 'connection', return_value=self.db)
        self.connection = p.start()
        self.addCleanup(p.stop)

    def criar(self, vendedor=8, existe=True):
        self.cur.fetchone.side_effect = [{'id': 7}, {'id_usuario': vendedor} if existe else None, {'id': 21}]
        return self.client.post('/api/conversas', headers=self.headers, json={'id_vendedor': vendedor})

    def listar(self, dados, uid=7):
        self.cur.fetchone.side_effect = [{'id': uid}]
        self.cur.fetchall.return_value = dados
        return self.client.get('/api/conversas', headers=self.headers)

    def mensagens(self, dados, uid=7, participante=True):
        self.cur.fetchone.side_effect = [{'id': uid}, {'id': 21} if participante else None]
        self.cur.fetchall.return_value = dados
        return self.client.get('/api/conversas/21/mensagens', headers=self.headers)

    def enviar(self, texto, uid=7, participante=True):
        self.cur.fetchone.side_effect = [{'id': uid}, {'id': 21} if participante else None]
        self.cur.lastrowid = 31
        return self.client.post('/api/conversas/21/mensagens', headers=self.headers, json={'texto': texto})

    def sem_insert(self):
        self.assertFalse(any('INSERT INTO' in c.args[0].upper() for c in self.cur.execute.call_args_list))
        self.db.commit.assert_not_called()

    def test_ta29_criar_conversa(self):
        r = self.criar()
        self.assertEqual(r.status_code, 200)
        self.assertEqual(r.get_json(), {'id': 21})
        self.assertTrue(any('INSERT INTO conversas' in c.args[0] and c.args[1] == (7, 8) for c in self.cur.execute.call_args_list))
        self.db.commit.assert_called_once()

    def test_ta30_reutilizar_conversa(self):
        for _ in range(2):
            r = self.criar()
            self.assertEqual(r.status_code, 200)
            self.assertEqual(r.get_json(), {'id': 21})
        inserts = [c for c in self.cur.execute.call_args_list if 'INSERT INTO conversas' in c.args[0]]
        self.assertEqual(len(inserts), 2)
        for c in inserts:
            self.assertIn('ON DUPLICATE KEY UPDATE', c.args[0])
            self.assertEqual(c.args[1], (7, 8))

    def test_ta31_vendedor_inexistente(self):
        self.assertEqual(self.criar(existe=False).status_code, 404)
        self.sem_insert()

    def test_ta32_conversa_consigo_mesmo(self):
        self.assertEqual(self.criar(vendedor=7).status_code, 400)
        self.sem_insert()

    def test_ta33_listar_conversas_da_conta(self):
        dados = [{'id': 21, 'id_comprador': 7, 'id_vendedor': 8}]
        for uid in (7, 8):
            r = self.listar(dados, uid)
            self.assertEqual(r.status_code, 200)
            self.assertEqual(r.get_json(), {'conversas': dados})
            sql, params = self.cur.execute.call_args.args
            self.assertIn('WHERE c.id_comprador=%s OR c.id_vendedor=%s', sql)
            self.assertEqual(params, (uid, uid))

    def test_ta34_lista_vazia(self):
        r = self.listar([])
        self.assertEqual(r.status_code, 200)
        self.assertEqual(r.get_json(), {'conversas': []})

    def verificar_envio(self, uid, texto):
        r = self.enviar(texto, uid)
        self.assertEqual(r.status_code, 201)
        self.assertEqual(r.get_json(), {'id': 31})
        sql, params = self.cur.execute.call_args.args
        self.assertIn('INSERT INTO mensagens', sql)
        self.assertEqual(params, (21, uid, texto.strip()))
        self.db.commit.assert_called_once()

    def test_ta35_enviar_comprador(self):
        self.verificar_envio(7, '  Vocês vendem bolo?  ')

    def test_ta36_responder_vendedor(self):
        self.verificar_envio(8, 'Sim, amanhã.')

    def test_ta37_ordem_cronologica(self):
        dados = [{'id': 32, 'id_remetente': 8, 'texto': 'Sim'}, {'id': 31, 'id_remetente': 7, 'texto': 'Tem bolo?'}]
        r = self.mensagens(dados)
        self.assertEqual(r.status_code, 200)
        self.assertEqual(r.get_json()['mensagens'], list(reversed(dados)))
        sql, params = self.cur.execute.call_args.args
        self.assertIn('ORDER BY id DESC LIMIT 100', sql)
        self.assertEqual(params, (21,))

    def test_ta38_mensagem_vazia(self):
        for texto in ('', '   ', None):
            with self.subTest(texto=texto):
                self.assertEqual(self.enviar(texto).status_code, 400)
        self.sem_insert()

    def test_ta39_mensagem_longa(self):
        self.assertEqual(self.enviar('a' * 1001).status_code, 400)
        self.sem_insert()
        self.verificar_envio(7, 'a' * 1000)

    def test_ta40_leitura_por_terceiro(self):
        self.assertEqual(self.mensagens([], uid=9, participante=False).status_code, 404)
        sql, params = self.cur.execute.call_args.args
        self.assertIn('id_comprador=%s OR id_vendedor=%s', sql)
        self.assertEqual(params, (21, 9, 9))
        self.cur.fetchall.assert_not_called()

    def test_ta41_envio_por_terceiro(self):
        self.assertEqual(self.enviar('Olá', uid=9, participante=False).status_code, 404)
        self.assertEqual(self.cur.execute.call_args.args[1], (21, 9, 9))
        self.sem_insert()

    def test_ta42_sem_autenticacao(self):
        for rota in ('/api/conversas', '/api/conversas/21/mensagens'):
            for metodo in ('GET', 'POST'):
                with self.subTest(rota=rota, metodo=metodo):
                    self.assertEqual(self.client.open(rota, method=metodo).status_code, 401)
        self.connection.assert_not_called()


if __name__ == '__main__':
    unittest.main()
