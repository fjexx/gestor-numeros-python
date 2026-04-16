
numeros = []

while True:
    
    print("***Gestor de números***")
    print("1. Agregar número \n" \
          "2. Ver números \n" \
          "3. Mostrar el mayor \n" \
          "4. Mostrar el menor \n" \
          "5. Promedio \n" \
          "6. Salir")
    
    opcion_str = input("Ingrese una opción: ").strip()

    if opcion_str == "":
        print("No puedes dejarlo vacío.")
        continue
    try:
        opcion = int(opcion_str)
    except ValueError:
        print("Ingrese un número válido.")
        continue

    #Agg numero
    if opcion == 1:

        while True:    
            num_str = input("Ingrese un número para agregar: ").strip()

            if num_str == "":
                print("No puedes dejarlo vacío.")
                continue
            try:
                num = int(num_str)
            except ValueError:
                print("Ingrese un número válido.")
            else:
                numeros.append(num)
                print("\n Número guardado con éxito.")
                print()
                break
    
    #Ver numeros
    elif opcion == 2:
        if not numeros:
            print("No hay números en la lista.")
        else:
            print("Los números guardados son: \n")

            for num in numeros:
                print(num)
        print()

    #Numero mayor
    elif opcion == 3:
        if not numeros:
            print("No hay números en la lista.")
        else:
            mayor = numeros[0]

            for num in numeros:
                if num > mayor:
                    mayor = num

            # mayor = max(numeros)
                    
            print(f"\n El número más grande en la lista es: {mayor}")
            print()
    
    #Numero menor
    elif opcion == 4:
        if not numeros: 
            print("\n No hay números en la lista.")
        else:
            menor = numeros[0]

            for num in numeros:
                if num < menor:
                    menor = num

            #menor = min(numeros)
                    
            print(f"\n El número más pequeño en la lista es: {menor}")
            print()

    #Promedio
    elif opcion == 5:
        if not numeros:
            print("No hay números en la lista.")
        else:
            suma = 0

            for num in numeros:
                suma += num

            promedio = suma / len(numeros)

            print(f"\n El promedio de todos los números es: {promedio:.2f}") #:.2f para mostrar 2 decimales
            print()
                

    #salir
    elif opcion == 6:
        print("Saliendo...")
        break

    else:
        print("Ingrese una opción válida.")