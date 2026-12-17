#!/usr/bin/env python
# coding: utf-8

# In[17]:


""" 5. calcule o sal´ario de um professor horista na Universidade XYZ. O programa deve perguntar o n´umero de horas trabalhadas, calcular e imprimir na tela o valor do sal´ario bruto,
do sal´ario l´ıquido e do total de descontos, sabendo que o desconto do imposto ´e 30% e
que o valor da hora-aula ´e R$ 40,00. """



a = float (input("Quantas horas foram trabalhadas?"))
b = a * 40 
x = b * 0.30
k = b - x
print ("salário bruto", b )
print ("salário líquido", k )
print ("desconto", x )


# In[ ]:




