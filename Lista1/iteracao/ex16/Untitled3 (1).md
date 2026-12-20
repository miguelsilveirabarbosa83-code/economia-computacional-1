```python
""" 16. calcule o retorno esperado de um ativo, dado que o usuário informa o retorno do ativo
sem risco (Rf ), o retorno da carteira de mercado (Rm) e o coeficiente de sensibilidade do retorno do ativo a variações no prêmio de risco de mercado (βi). Considere que a fórmula para calcular o retorno esperado de um ativo qualquer é dada por E(Ri) = Rf + βi.E [Rm − Rf ] """

RF = float(input("Digite aqui o Retorno do Ativo sem Risco (RF): "))
RM = float(input("Digite aqui o Retorno da Carteira de Mercado (RM): ")) 
βi = float(input("Digite aqui o coeficiente de sensibilidade do retorno do ativo a variações no prêmio de risco de mercado (βi): "))

# Retorno esperado do ativo é dado por E(Ri) = Rf + βi. [Rm - Rf]
X = RF + βi * (RM - RF)

print(f"Retorno esperado pelo ativo: {X:.2f}")
```

    Digite aqui o Retorno do Ativo sem Risco (RF):  10.5
    Digite aqui o Retorno da Carteira de Mercado (RM):  16.5
    Digite aqui o coeficiente de sensibilidade do retorno do ativo a variações no prêmio de risco de mercado (βi):  1.5
    

    Retorno esperado pelo ativo: 19.50
    


```python

```
