print("\033c")

resp="si"
contador=0
acumulador=0

while resp == "si":
    nombre = input("Ingrese el nombre: ")
    num_horas = float(input("Ingrese el número de horas trabajadas: "))
    sueldo_hora = float(input("Ingrese el sueldo por hora: "))

    sueldo_sub = num_horas*sueldo_hora

    if num_horas == 10:
        aumento = 0.20
    elif num_horas == 15:
        aumento = 0.30
    elif num_horas == 20:
        aumento = 0.15
    elif num_horas == 25:
        aumento = 0.08

    sueldo_aumento = sueldo_sub * aumento
    sueldo_total = (sueldo_sub*aumento) + sueldo_sub
    
    print(f"El sueldo con aumento es: {sueldo_total} y el aumento es de: {sueldo_aumento}")

    resp=input("Deseas tomar otra captura? si/no ").lower().strip()
    
    contador= contador + 1
    acumulador = acumulador + sueldo_total

print(f"El total de usuarios ingresados es de {contador} y el total de todos los sueldos sumados es de {acumulador}")
