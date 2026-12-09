from app import *
import unittest
class Tests(unittest.TestCase):
 def test_parallel(self): self.assertEqual(schedule([Job(1,5,8),Job(2,5,8)])['makespan'],5)
 def test_serial(self): self.assertEqual(schedule([Job(1,5,9),Job(2,5,9)])['makespan'],10)
 def test_invalid(self):
  with self.assertRaises(ValueError):schedule([Job(1,5,17)])
 def test_complete(self):self.assertEqual(benchmark()['shortest']['completed'],200)
 def test_empty(self):self.assertEqual(schedule([])['makespan'],0)
