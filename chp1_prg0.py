#!/usr/bin/env python3

"""
Book: Practical Linear Algebra for DS
Name: chp1_prg0.py
Description: Prove the commutivity principle of multiplication, which states that a × b = b × a

"""
import numpy as np

def comm_princp_mul(a,b):
   print(f"a * b = {a * b}")
   print(f"b * a = {b * a}")
   return a * b - b * a


if __name__ == "__main__":
    
    a = np.random.randn() 
    b = np.random.randn()

    print("a * b - b * a =",comm_princp_mul(a,b)," hence proved that a × b = b × a")
