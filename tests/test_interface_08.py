"""Verificações estáticas da interface; não substituem abrir o APK."""
import unittest
from pathlib import Path
from ast import parse, walk, ImportFrom, literal_eval, Assign, Name
ROOT=Path(__file__).resolve().parents[1]
MAIN=(ROOT/'app'/'main.py').read_text(encoding='utf8')
UI=(ROOT/'app'/'ui_theme.py').read_text(encoding='utf8')
class TestInterface(unittest.TestCase):
    def test_python_sintaxe(self):
        parse(MAIN);parse(UI)
    def test_navegacao_voltar(self):
        self.assertIn('def go_back(self)',MAIN)
        self.assertIn('Window.bind(on_keyboard=self._handle_android_back)',MAIN)
        self.assertIn('Voltar',MAIN)
    def test_paginas_principais(self):
        for method in ['mode_screen','home_screen','map_screen','offers_screen',
                       'cart_screen','products_screen','orders_screen','profile_screen','store_screen']:
            self.assertIn('def '+method+'(self)',MAIN)
    def test_componentes_reutilizaveis(self):
        for name in ['FriendlyButton','NavButton','surface','section']:
            self.assertIn(name,UI)
    def test_icones_navegacao(self):
        for name in ['home','map','products','orders','profile']:
            self.assertTrue((ROOT/'app'/'assets'/'ui_icons'/(name+'.png')).is_file())
    def test_mapa_ufrpe(self):
        self.assertTrue((ROOT/'app'/'assets'/'mapa_ufrpe_recife.jpg').is_file())
        tree=parse((ROOT/'app'/'campus_embedded_map.py').read_text(encoding='utf8'))
        points=next(literal_eval(n.value) for n in tree.body if isinstance(n,Assign)
                    and any(isinstance(t,Name) and t.id=='CAMPUS_POINTS' for t in n.targets))
        self.assertEqual(len(points),9)
        self.assertTrue(any(isinstance(n,ImportFrom) and n.module=='campus_embedded_map'
                            and any(a.name=='CAMPUS_POINTS' for a in n.names) for n in walk(parse(MAIN))))
        for point in ['CEGEN','RU','Reitoria','Biblioteca Central','CEGOE',
                      'Biblioteca Setorial','CEAGRI II / DC','DEAGRI','DMV']:
            self.assertIn(point,points)
if __name__=='__main__':unittest.main()
