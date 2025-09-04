from sympy import symbols, Eq, sympify
import numpy as np
import math as m
import matplotlib.pyplot as plt
from sympy.polys.polytools import sympy
import temp

def simp(a):
  j,k = a.split('=')
  x,y,z = sympy.symbols('x y z')
  m =   Eq(sympy.sympify(j),sp.sympify(k))
  return m

def s(a):
  m = sympy.solve(simp(a))
  print(m)

def g(a):
  temp.p(a)


  
  






  


