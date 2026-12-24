```python
""" 9. leia o peso e a altura de uma pessoa, calcule seu índice de massa corporal (IMC), classifique
essa pessoa de acordo com a tabela abaixo e escreva na tela a condição da pessoa:
IMC Condição
menor que ou igual a 18,5 excessivamente magro
maior que 18,5 até 25 peso normal
maior que 25 até 30 sobrepeso
maior que 30 obeso """

a = float(input("Digite aqui seu peso"))
b = float(input("Digite aqui sua altura"))

x = a/b**2
if x <= 18.5:
    print("Excessivamente magro")
elif 18.5 < x <= 25:
    print("Peso normal")
elif 25 < x <= 30:
    print("Sobrepeso")
elif x > 30:
    print("Obeso")


```

    Digite aqui seu peso 80
    Digite aqui sua altura 1.80
    

    Peso normal
    


```python

```
