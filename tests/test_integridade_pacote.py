"""Checagens estáticas; não substituem testes funcionais no Android e Render."""
from pathlib import Path
import unittest

ROOT=Path(__file__).resolve().parents[1]
NAMES=['CEGEN','RU','Reitoria','Biblioteca Central','CEGOE',
       'Biblioteca Setorial','CEAGRI II / DC','DEAGRI']

class TestPacote(unittest.TestCase):
    def test_fontes_python_compilam(self):
        for relative in ('app/main.py','app/api.py','backend/server.py'):
            compile((ROOT/relative).read_text(encoding='utf-8'),relative,'exec')

    def test_pontos_novos_incluidos_na_migracao(self):
        sql=(ROOT/'backend/migracao.sql').read_text(encoding='utf-8')
        for name in NAMES:self.assertIn("'"+name+"'",sql)

    def test_foto_e_nome_da_loja_tem_tabelas(self):
        sql=(ROOT/'backend/migracao.sql').read_text(encoding='utf-8')
        self.assertIn('CREATE TABLE IF NOT EXISTS fotos',sql)
        self.assertIn('CREATE TABLE IF NOT EXISTS nomes_lojas',sql)

    def test_mapa_existe(self):
        mapfile=ROOT/'app/assets/mapa_ufrpe_recife.jpg'
        self.assertTrue(mapfile.is_file())
        self.assertGreater(mapfile.stat().st_size,20000)

    def test_api_publica_por_https(self):
        config=(ROOT/'app/config.py').read_text(encoding='utf-8')
        self.assertIn('https://',config)

    def test_exclusao_trata_produto_pausado(self):
        server=(ROOT/'backend/server.py').read_text(encoding='utf-8')
        self.assertIn("if cur.rowcount==0:",server)
        self.assertIn("SELECT id FROM produtos WHERE id=%s AND id_vendedor=%s",server)

if __name__=='__main__':unittest.main()
