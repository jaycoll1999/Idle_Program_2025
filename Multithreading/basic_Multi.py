"""Multithreading in python"""
"""process: single task entity or prcess."""
"""thread:it is mutiple thread."""


import time

def func(seconds):
    print(f"the process is sleeping {seconds} seconds")
    time.sleep(seconds)



#normal function calling here
    
f1=func(5)
f2=func(3)
f3=func(1)

