productos = {
    "M001": ["Alimento Premium", "comida", "DogPlus", 10, True, False],
    "M002": ["Arena Aglomerante", "higiene", "CatClean", 8, False, False],
    "M003": ["Snack Dental", "snack", "BiteJoy", 1, True, True],
    "M004": ["Shampoo Suave", "higiene", "PetCare", 0.5, False, True],
    "M005": ["Correa Nylon", "accesorio", "WalkPro", 0.3, True, False],
    "M006": ["Cama Mediana", "accesorio", "CozyPet", 2, False, False]
}

stock = {
    "M001": [32990, 12],
    "M002": [9990, 0],
    "M003": [5490, 25],
    "M004": [7990, 5],
    "M005": [11990, 7],
    "M006": [24990, 3]
}

def mostrar_menu():
    print("\n======== MENÚ PRINCIPAL ========")
    print("1. Unidades por categoría.")
    print("2. Buscar productos por rango de precio.")
    print("3. Actualizar precio.")
    print("4. Agregar producto.")
    print("5. Eliminar producto.")
    print("6. Salir.")

def leer_opcion():
    while True:
        try:
            opcion = int(input("Ingrese opción: "))
            if 1 <= opcion <= 6:
                return opcion
            
            print("Debe ingresar una opción válida.")
            
        except:
            print("Debe ingresar una opción válida.")

def buscar_codigo(codigo):
    codigo = codigo.upper()
    return codigo in productos

def validar_codigo(codigo):
    codigo = codigo.upper()
    if codigo == "":
        return False

    if buscar_codigo(codigo):
        return False
    
    return True

def validar_texto(texto):
    return texto.strip() != ""

def validar_peso(peso):
    return peso > 0

def validar_precio(precio):
    return precio > 0

def validar_stock(unidades):
    return unidades >= 0

def validar_si_no(valor):
    valor = valor.upper()

    return valor == "S" or valor == "N"

def unidades_categoria(categoria):
    categoria = categoria.lower()
    total = 0
    existe = False
    
    for codigo in productos:
        if productos[codigo][1].lower() == categoria:
            total += stock[codigo][1]
            existe = True
            
    if existe:
        print(f"Total de unidades en categoría '{categoria}': {total}")
        
    else:
        print("Categoría no encontrada.")

def busqueda_precio(precio_min, precio_max):
    encontrado = False
    for codigo in stock:
        precio = stock[codigo][0]
        if precio_min <= precio <= precio_max:
            print("-----------------------------------")
            print("Código: ", codigo)
            print("Nombre: ", productos[codigo][0])
            print("Precio: $", precio)
            print("Stock: ", stock[codigo][1])
            encontrado = True

    if not encontrado:
        print("No existen productos en ese rango.")

def actualizar_precio():
    codigo = input("Ingrese código del producto: ").upper()
    if not buscar_codigo(codigo):
        print("El código no existe.")
        return
    
    while True:
        try:
            nuevo_precio = int(input("Ingrese el nuevo precio: "))
            if validar_precio(nuevo_precio):
                stock[codigo][0] = nuevo_precio
                print("Precio actualizado correctamente.")
                break
            else:
                print("El precio debe ser mayor que cero.")
        except:
            print("Debe ingresar un número válido.")

def agregar_producto():
    while True:
        codigo = input("Código: ").upper()
        if validar_codigo(codigo):
            break
        
        print("Código inválido o ya existe.")

    while True:
        nombre = input("Nombre: ")
        if validar_texto(nombre):
            break
        
        print("Debe ingresar un nombre.")

    while True:
        categoria = input("Categoría: ").lower()
        if validar_texto(categoria):
            break
        
        print("Debe ingresar una categoría.")

    while True:
        marca = input("Marca: ")
        if validar_texto(marca):
            break
        
        print("Debe ingresar una marca.")

    while True:
        try:
            peso = float(input("Peso (kg): "))
            if validar_peso(peso):
                break
            
            print("El peso debe ser mayor que cero.")
            
        except:
            print("Debe ingresar un número válido.")

    while True:
        importado = input("¿Es importado? (S/N): ").upper()
        if validar_si_no(importado):
            break
        
        print("Ingrese S o N.")

    while True:
        cachorro = input("¿Apto para cachorro? (S/N): ").upper()
        if validar_si_no(cachorro):
            break
        
        print("Ingrese S o N.")

    while True:
        try:
            precio = int(input("Precio: "))

            if validar_precio(precio):
                break
            
            print("El precio debe ser mayor que cero.")

        except:
            print("Debe ingresar un número válido.")

    while True:
        try:
            unidades = int(input("Stock: "))
            if validar_stock(unidades):
                break
            
            print("El stock no puede ser negativo.")
            
        except:
            print("Debe ingresar un número válido.")

    productos[codigo] = [
        nombre,
        categoria,
        marca,
        peso,
        importado == "S",
        cachorro == "S"
    ]

    stock[codigo] = [precio, unidades]
    print("Producto agregado correctamente.")

def eliminar_producto():
    codigo = input("Ingrese el código del producto a eliminar: ").upper()
    if buscar_codigo(codigo):
        del productos[codigo]
        del stock[codigo]
        print("Producto eliminado correctamente.")

    else:
        print("El código no existe.")

while True:
    mostrar_menu()
    opcion = leer_opcion()
    if opcion == 1:
        categoria = input("Ingrese la categoría: ")
        unidades_categoria(categoria)

    elif opcion == 2:
        while True:
            try:
                minimo = int(input("Precio mínimo: "))
                maximo = int(input("Precio máximo: "))

                if minimo > maximo:
                    print("El precio mínimo no puede ser mayor que el máximo.")
                else:
                    break
                
            except:
                print("Debe ingresar números válidos.")

        busqueda_precio(minimo, maximo)

    elif opcion == 3:
        actualizar_precio()

    elif opcion == 4:
        agregar_producto()

    elif opcion == 5:
        eliminar_producto()

    elif opcion == 6:
        print("Programa finalizado.")
        break
