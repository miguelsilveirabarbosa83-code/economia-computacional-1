#!/usr/bin/env python
# coding: utf-8

# In[8]:


"""10. solicite o valor de um capital, o prazo de investimento, a taxa de juros, calcule e imprima
na tela o valor capitalizado."""

# Aqui o usúario irá digitar as informações.

a = float(input("Digite aqui o valor do capital:"))
b = float(input("Digite aqui o prazo de investimento em meses:"))
c = float(input("Digite aqui a taxa de juros % :"))

# Aqui a fórmula dos Juros compostos M = c * (1 + i)**n foi codificada.

x = a * (1+c/100) ** b

print(f"Valor capitalizado: R${x:.2f}")






# In[ ]:





# In[ ]:




