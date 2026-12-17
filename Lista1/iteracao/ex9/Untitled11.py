#!/usr/bin/env python
# coding: utf-8

# In[3]:


""" 9. resolva uma equa¸c˜ao do segundo grau."""

# Aqui o usúario irá digitar o coeficiente A, B e o termo indepedente

a = float(input("digite aqui o coeficiente A"))
b = float(input("digite aqui o coeficiente B"))
c = float(input("digite aqui o termo independente"))

# Resolução da equação linear

x = (b**2 - 4*a*c)
k = (- (b) + (x)**0.5)/(2*a)
l = (- (b) - (x)**0.5)/(2*a)

print(k)
print(l)


# In[ ]:




