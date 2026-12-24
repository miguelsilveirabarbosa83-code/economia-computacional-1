#!/usr/bin/env python
# coding: utf-8

# In[6]:


""" 10. dado o número de horas trabalhadas por um empregado de uma empresa que paga R$
20,00 por hora trabalhada e desconta imposto de renda (ir) segundo a tabela abaixo,
determine o salário líquido do empregado.
Salário bruto Alíquota de IR
menor que ou igual a 1000,00 0
maior que 1000,00 até 2500,oo 10%
maior que 2500,00 até 5000,00 20%
maior que 5000,00 35% """

a = float(input("Digite aqui as horas trabalhadas"))

x = a*20

y = x*0.10
h = x*0.20
i = x*0.35

if x <= 1000:
    print (f"Seu salário líquido é {x}")
elif 1000  <  x  <= 2500:
    print (f"Seu salário líquido é {x-y}")
elif 2500 < x <= 5000:
    print (f"Seu salário líquido é {x-h}")
elif x > 5000:
    print (f"Seu salário é {x-i}")



# In[ ]:





# In[ ]:




