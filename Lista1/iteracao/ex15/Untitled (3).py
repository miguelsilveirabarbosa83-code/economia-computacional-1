#!/usr/bin/env python
# coding: utf-8

# In[4]:


""" 15. leia do teclado 3 valores reais e os imprima na tela em ordem crescente. """

a = float(input("Digite aqui o primeiro número: "))
b = float(input("Digite aqui o segundo número: "))
c = float(input("Digite aqui o terceiro número: "))

if a > b:
    a, b = b, a
if a > c:
    a, c = c, a
if b > c:
    b, c = c, b



print(f"ordem crescente: {a}, {b} e {c}")


# In[ ]:




