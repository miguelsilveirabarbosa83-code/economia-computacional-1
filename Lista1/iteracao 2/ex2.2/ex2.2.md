```python
""" 2. leia um número e imprima na tela a mensagem ”O número é par.”se o número lido for
par e ”O número é impar”se o número lido for ímpar. Em caso de número não inteiros
ou negativos, imprima na tela ”Este número não é válido". """

x = float(input("Digite aqui o número"))

if x < 0 or x % 1 != 0:
    print("Esse número não é valido")
elif x % 2 == 0:
    print("O seu número é par")
else:
    print("O seu número é ímpar")

```

    Digite aqui o número 5
    

    O seu número é ímpar
    


```python

```
