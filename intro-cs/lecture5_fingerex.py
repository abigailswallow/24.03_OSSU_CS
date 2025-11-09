#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Sat Nov  8 17:45:59 2025

@author: abigailswallow
"""

my_str = "abcdefg"
new_str = ''
for i in range(0, len(my_str), 2):
    new_str += my_str[i]
print(new_str)