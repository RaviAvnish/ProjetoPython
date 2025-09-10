#Faça uma pergunta que leia a largura e a altura de uma parede em metros, 
#calcule a sua área e a quantidade de tinta necessária para pintá-la, 
#sabendo que cada litro de tinta pinta uma área de 2m².

n1=float(input("Insira a Largura da sua parede em metros "))
n2=float(input("Insira a Altura da sua parede "))
a=n1*n2
l=a/2

print(f"A area da sua parede é {a}m², voce irá precisar de {l:.2f} litros de tinta para pintala.")