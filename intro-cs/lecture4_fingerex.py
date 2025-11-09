#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Fri Nov  7 16:22:50 2025

@author: abigailswallow
"""
import math
N = 216
found = False
for i in range(math.ceil(N**(1/3))+1):
    print(i)
    if i**3 == N:
        print(f"The cube root of {N} is {i}")
        found = True
if not found:
    print("error")