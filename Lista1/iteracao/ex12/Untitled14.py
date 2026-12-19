#!/usr/bin/env python
# coding: utf-8

# In[8]:


""" 12. calcule á area de um círculo e o comprimento de sua circunferéncia cujo raio será informado
pelo usuário. """

# Aqui o usuário irá digitar o raio.

r = float(input("Digite o raio do círculo - em cm - aqui: "))

# Fórmula da área de um círculo.

area = (3.1415 * r**2)

circunferencia = (2 * 3.1415 * r)

print(f"A área é: {area:.2f} cm**2")

print(f"A circunferência é: {circunferencia:.2f} cm")




# In[ ]:




