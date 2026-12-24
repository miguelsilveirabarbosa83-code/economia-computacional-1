```python
""" 8. solicite as notas de um aluno nas avaliacões previstas no plano de ensino desta disciplina,
calcule a sua média e informe se o aluno está aprovado ou reprovado com base nas notas
obtidas, incluindo a recuperacão. Use este programa para avaliar seu próprio desempenho
na disciplina. """


a = float(input("Digite aqui a primeira avaliação"))
b = float(input("Digite aqui a segunda avaliação"))
c = float(input("Digite aqui a terceira avaliação"))

# média simples
x = (a + b + c)/3

if x >= 6:
    print("Aprovado")
else:
    print("recuperação")
    y = float(input("Digite aqui sua nota da recuperação"))

# Recuperação

if y >= 6:
    print("Aprovado")
else:
    print("Reprovado")
    
```

    Digite aqui a primeira avaliação 2
    Digite aqui a segunda avaliação 1
    Digite aqui a terceira avaliação 3
    

    recuperação
    

    Digite aqui sua nota da recuperação 12
    

    Aprovado
    


```python

```
