#!/usr/bin/env python
# coding: utf-8

# In[20]:


""" 6. determine o n-´esimo termo e a soma dos termos de uma progress˜ao aritm´etica onde n,
primeiro termo e a raz˜ao s˜ao dados pelo usu´ario. """

# Aqui o usúario irá digitar os seguintes dados: termo inicial, razão e a posição do termo.


a = float(input("Digite o termo inicial:"))
b = float(input("Digite a razão:"))
c = float(input("Posição do termo que você deseja descobrir:"))

# Fórmula da para obter o n-ésimo termo.

x = a + (c-1) * b
print (f"{x} é o termo obtido partindo de {a} na razão {b}.")

# Fórmula para obter a soma dos termos até o n-ésimo termo.

sum = (a + x) * c / 2
print (f"{sum} é a soma dos termos até {c} partindo de {a} na razão {b}.")


# In[ ]:




