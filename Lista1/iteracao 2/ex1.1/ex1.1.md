```python
""" 1. leia um número e imprima na tela o seu dobro se ele for menor do que 10. Se o número
for de 10 até 20, imprima a sua metade. Em qualquer outro caso, imprima na tela que o
número não é válido. """

x = float(input("Digite aqui o número: ")) 

if x < 10:
    print (f"Seu dobro é: {x*2}")
elif 10 <= x <= 20: 
    print (f"Sua metade é: {x/2}")
else: 
    print ("Número invalido")

```

    Digite aqui o número:  12.3456789
    

    Sua metade é: 6.17283945
    


```python

```
