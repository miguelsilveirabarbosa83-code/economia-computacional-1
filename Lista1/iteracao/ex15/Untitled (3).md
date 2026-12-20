```python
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
```

    Digite aqui o primeiro número:  2
    Digite aqui o segundo número:  3
    Digite aqui o terceiro número:  4
    

    ordem crescente: 2.0, 3.0 e 4.0
    


```python

```
