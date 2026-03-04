while True:
    numero = int(input("digite o numero correto"))
    if numero == 0:
         print("nenhum numero digitado")
         break
    
    maior = numero
    menor = numero
    break
    
while True:
     numero = int(input("digite outro numero "))
     if numero == 0:
          break
     
     if numero > maior:
          maior = numero

     if numero < menor:
          menor = numero

print("maior numero", maior)
print("menor numero", menor )