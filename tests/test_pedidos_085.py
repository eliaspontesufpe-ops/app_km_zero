"""Testes locais de contrato/estrutura; NÃO validam Render/TiDB real."""
import ast
import sqlite3
import unittest
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]

class TestPedidos085(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.backend=(ROOT/'backend/server.py').read_text(encoding='utf-8')
        cls.frontend=(ROOT/'app/main.py').read_text(encoding='utf-8')
        cls.migration=(ROOT/'backend/migracao_pedidos_avaliacoes.sql').read_text(encoding='utf-8')

    def test_fontes_compilam(self):
        ast.parse(self.frontend)
        ast.parse(self.backend)

    def test_numeracao_crescente_sem_alterar_ids(self):
        # Simula a ordenação SQL e verifica que IDs internos descontínuos
        # geram numeração de exibição 1,2,3 para um usuário específico.
        db=sqlite3.connect(':memory:')
        db.executescript('CREATE TABLE pedidos(id INTEGER, usuario INTEGER); '
                         'INSERT INTO pedidos VALUES (120003,5),(180003,5),(210003,5),(900,7);')
        cur=db.execute('''SELECT id,ROW_NUMBER() OVER (ORDER BY id) AS numero_exibicao
                          FROM pedidos WHERE usuario=5 ORDER BY id ASC''')
        self.assertEqual(cur.fetchall(),[(120003,1),(180003,2),(210003,3)])
        self.assertIn('ROW_NUMBER() OVER (ORDER BY p.id ASC)',self.backend)
        self.assertIn("result.sort(key=lambda record:int(record['numero_exibicao']))",self.backend)
        db.close()

    def test_ver_pedido_com_itens_e_total(self):
        self.assertIn("@app.get('/api/pedidos/<int:pid>')",self.backend)
        for part in ('i.quantidade','i.preco_unitario_centavos','i.subtotal_centavos','p.valor_centavos'):
            self.assertIn(part,self.backend)
        self.assertIn('def open_order_detail',self.frontend)
        self.assertIn("'Ver pedido'",self.frontend)

    def test_controle_de_acesso_pedido_e_avaliacao(self):
        self.assertIn('p.id_comprador=%s OR p.id_vendedor=%s',self.backend)
        self.assertIn("pedido['id_comprador']!=g.user['id']",self.backend)
        self.assertIn("pedido['id_vendedor']!=g.user['id']",self.backend)
        self.assertIn("pedido['status']!='CONCLUIDO'",self.backend)

    def test_avaliacao_unica_no_banco(self):
        self.assertIn('id_pedido BIGINT UNSIGNED NOT NULL PRIMARY KEY',self.migration)
        self.assertIn('if not 1<=nota<=5',self.backend)
        self.assertIn('len(comentario)>500',self.backend)
        self.assertIn('INSERT INTO avaliacoes_pedidos',self.backend)

    def test_whatsapp_e_menu_mantidos(self):
        self.assertIn("'Falar com o vendedor'",self.frontend)
        self.assertIn("'whatsapp'",self.frontend)
        for name in ('Início','Mapa','Vitrine','Pedidos','Perfil'):
            self.assertIn("('"+name+"'",self.frontend)

if __name__=='__main__':
    unittest.main()
