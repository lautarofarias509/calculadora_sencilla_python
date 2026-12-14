valor_1 = int(input("ingresar valor: "))
valor_2 = int(input("ingresar otro valor: "))

print("calculadora")
print("1: sumar")
print("2: restar")
print("3: multipplicar")
print("4: dividir")

opcion = input("ingresar una opcion: ")

if opcion == "1":
    resultado = valor_1 + valor_2
elif opcion == "2":
    resultado = valor_1 - valor_2
elif opcion == "3":
    resultado = valor_1 * valor_2
elif opcion == "4":
    resultado = valor_1 // valor_2

elif opcion not in "1234":
    print("opcion invalida")

resultado_final = resultado
print("el resultado es: " , resultado_final)
    
