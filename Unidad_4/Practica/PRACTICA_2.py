"""Calcular el area de un rectangulo"""
import unittest
def suma(a,b):
    return a + b
def resta(a,b):
    return a - b
def multiplicacion(a,b):
    return a * b
def division(a,b):
    if b ==0:
     return "no hay division entrev 0 nop"
    return a/b
class PruebasFuncionales(unittest.TestCase):
   def test_suma(self):
      self.assertEqual(suma(93, 10),103)
   def test_resta(self):
      self.assertEqual(resta(93, 10),83)
   def test_multiplicacion(self):
      self.assertEqual(multiplicacion(93, 10), 930)
   def test_division(self):
      self.assertEqual(division(93, 10),9.3)