n1 = int(input("Digite um Numero: "))
n2 = int(input("Digite outro Numero: "))

s = n1 + n2
m = n1 * n2
d = n1 / n2
di = n1 // n2
e = n1 ** n2

print(" A Soma é {},\n o produto é {} \n e a divisão é {:.3f}".format (s, m, d), end=" >>> ")
print("\n Divisão inteira é {}\n e a Potencia é {}".format(di, e))
  

#Operadores aritméticos

#soma = 2 + 3
#subtracao = 5 - 2
#multiplicacao = 4 * 2
#divisao = 10 / 2
#divisao_inteira = 10 // 3
#exponenciacao = 2 ** 3
#modulo = 10 % 3 # Resto da divisão  

#Ordem de precedência

#1 - ()
#2 - **
#3 - * / // %
#4 - + -

# \n -> Pula linha
# end=" " -> Continua na mesma linha
# {:.3f} -> Limita a quantidade de casas decimais
# , -> Separa os valores
# {} -> Onde os valores serão colocados