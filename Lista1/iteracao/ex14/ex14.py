#!/usr/bin/env python
# coding: utf-8

# In[6]:


""" 14. calcule a distância entre dois pontos de coordenadas, respectivamente, (x1, x2) e (x1, x2).
Tais coordenadas devem ser lidas do teclado. Use a fórmula da distância euclideana entre
dois pontos. """

x1 = float(input("Digite aqui x1: "))
y1 = float(input("Digite aqui y1: "))
x2 = float(input("Digite aqui x2: "))
y2 = float(input("Digite aqui y2: "))

# fÓRMULA DA DISTANCIA EUCLIDIANA
x = (x2-x1)**2
y = (y2-y1)**2

sum = x + y

X = sum**0.5

print(f" A distância entre os dois pontos é {X:.2f}")


# In[ ]:




