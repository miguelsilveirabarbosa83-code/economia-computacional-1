```python
""" 7. refa¸ca o exerc´ıcio anterior para a progress˜ao geom´etrica."""

# Aqui o usúario irá digitar os seguintes dados: termo inicial, razão e a posição do termo.


a = float(input("Digite o termo inicial:"))
b = float(input("Digite a razão:"))
c = float(input("Posição do termo que você deseja descobrir:"))

# Fórmula da para obter o n-ésimo termo.
    
x = a * b**(c-1)
print (f"{x} é o termo obtido partindo de {a} na razão {b}.")

# Fórmula para obter a soma dos termos até o n-ésimo termo.

sum = (a*(b**c-1)) / (b-1)
print (f"{sum} é a soma dos termos até {c} partindo de {a} na razão {b}.")

```

    Digite o termo inicial: 2
    Digite a razão: 3
    Posição do termo que você deseja descobrir: 5
    

    162.0 é o termo obtido partindo de 2.0 na razão 3.0.
    242.0 é a soma dos termos até 5.0 partindo de 2.0 na razão 3.0.
    


```python

```
