```python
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
```

    Digite o termo inicial: 1
    Digite a razão: 2
    Posição do termo que você deseja descobrir: 2
    

    3.0 é o termo obtido partindo de 1.0 na razão 2.0.
    4.0 é a soma dos termos até 2.0 partindo de 1.0 na razão 2.0.
    


```python

```
