# -*- coding: utf-8 -*-
"""Python ile Algoritmalar: sayfalardaki Python kodunu denetler, renklendirir, calistirir ve ciktisini yerine yazar.
Kurallar ve isaretler tools/ds_python/kod.py ile aynidir (orada yazili); yalniz klasor files/alg_python.

    PYTHONUTF8=1 python tools/alg_python/kod.py [NN ...] [--yeniden]
"""
import importlib.util
import os
import sys

sys.dont_write_bytecode = True
t = importlib.util.spec_from_file_location('ds_kod', os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'ds_python', 'kod.py'))
m = importlib.util.module_from_spec(t)
t.loader.exec_module(m)
m.main('alg_python', 11)
