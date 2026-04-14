# Algoritmo PeajeEjes
# Solicita cantidad de ejes y calcula valor con incremento del 3%

ejes = int(input("Ingrese cantidad de ejes (2-5): "))

if ejes == 2:
    valorBase = 3500
elif ejes == 3:
    valorBase = 4500
elif ejes == 4:
    valorBase = 6500
elif ejes == 5:
    valorBase = 8000
else:
    print("Cantidad de ejes no válida")
  
    exit()  

# Cálculos
incremento = valorBase * 0.03
total = valorBase + incremento

# Salida 
print("Cantidad de ejes: ", ejes)
print("Valor pagado: $", valorBase)
print("Incremento (3%): $", incremento)
print("Total a pagar: $", total)