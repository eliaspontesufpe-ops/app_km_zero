"""Verificações estáticas do fluxo proposto; NÃO são testes Android ou da API real."""
import ast
import sys
import unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'app'))
from campus_embedded_map import CAMPUS_POINTS,google_map_html

class TestMudancas084(unittest.TestCase):
    def test_compilacao_fontes(self):
        for name in ('app/main.py','app/campus_embedded_map.py','backend/server.py'):
            ast.parse((ROOT/name).read_text(encoding='utf-8'))
    def test_nao_confirma_sem_whatsapp(self):
        src=(ROOT/'app/main.py').read_text(encoding='utf-8')
        self.assertIn("'Finalizar pelo WhatsApp'",src)
        self.assertNotIn("'Confirmar',lambda:self.checkout(False)",src)
        self.assertIn('self._pending_seller_contact',src)
    def test_reabrir_pedido_sem_novo_post(self):
        src=(ROOT/'app/main.py').read_text(encoding='utf-8')
        method=next(n for n in ast.walk(ast.parse(src))
                    if isinstance(n,ast.FunctionDef) and n.name=='contact_seller_for_order')
        calls=[n for n in ast.walk(method) if isinstance(n,ast.Call)
               and isinstance(n.func,ast.Attribute) and n.func.attr=='request']
        self.assertEqual(len(calls),1)
        call=calls[0]
        self.assertEqual(ast.unparse(call.args[0]), "'/pedidos/' + str(order_id) + '/contato'")
        self.assertEqual(len(call.args),1)
        self.assertFalse(any(k.arg=='method' for k in call.keywords))
        self.assertIn("@app.get('/api/pedidos/<int:pid>/contato')",(ROOT/'backend/server.py').read_text())
    def test_mapa_e_nove_pontos_sem_gps(self):
        self.assertEqual(len(CAMPUS_POINTS),9)
        html=google_map_html('TEST_KEY')
        self.assertIn('initMap',html)
        self.assertIn('google.maps.importLibrary',html)
        self.assertNotIn('getCurrentPosition',html)
    def test_chave_google_nao_incorporada(self):
        txt=(ROOT/'app/google_maps_config.py').read_text()
        self.assertIn("GOOGLE_MAPS_API_KEY = ''",txt)

if __name__=='__main__':unittest.main()
