import sys
import unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'app'))
from campus_google_maps import CAMPUS_POINTS, maps_url

class TestMapaSemGPS(unittest.TestCase):
    def test_nove_pontos(self):
        self.assertEqual(len(CAMPUS_POINTS),9)
        self.assertIn('DMV',maps_url('DMV'))
    def test_link_do_campus(self):
        u=maps_url()
        self.assertIn('https://www.google.com/maps/search/',u)
        self.assertIn('api=1',u)
    def test_ponto_tem_contexto(self):
        u=maps_url('CEGOE')
        self.assertIn('CEGOE',u)
        self.assertIn('Recife',u)
        self.assertNotIn('user_location',u)
    def test_ponto_desconhecido(self):
        with self.assertRaises(ValueError):maps_url('Nenhum')
