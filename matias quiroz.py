#=====================
#Diccionarios
#=====================

productos = {
    'M001': ['Alimento Premium', 'comida', 'DogPlus', 10, True, False],
    'M002': ['Arena Aglomerante', 'higiene', 'CatClean', 8, False, False],
    'M003': ['Snack Dental', 'snack', 'BiteJoy', 1, True, True],
    'M004': ['Shampoo Suave', 'higiene', 'PetCare', 0.5, False, True],
    'M005': ['Correa Nylon', 'accesorio', 'WalkPro', 0.3, True, False],
    'M006': ['Cama Mediana', 'accesorio', 'CozyPet', 2, False, False],

} 

stock = {
    'M001': [32990, 12],
    'M002': [9990, 0],
    'M003': [5490, 25],
    'M004': [7990, 5],
    'M005': [11990, 7],
    'M006': [24990, 3],

}

#=====================
#Funciones
#=====================

def unidades_categoria(categoria):
    total = 0
    for codigo, datos in productos.items():
        if datos[1] == categoria:
            total += stock[codigo][1]
            print(f"producto: {datos[0]}, unidades: {stock[codigo][1]}")
    return total

def busqueda_precio(p_min, p_max):
    resultados = []
    for codigo, datos in productos.items():
        precio = stock[codigo][0]
        if p_min <= precio <= p_max:
            resultados.append((datos[0], precio))
            print(f"producto: {datos[0]}, precio: {precio}")
    return resultados

def actualizar_precio(codigo, nuevo_precio):
    if codigo in stock:
        stock[codigo][0] = nuevo_precio
        print(f"precio del producto {productos[codigo][0]} actualizado a {nuevo_precio}")
        print(f"nuevo precio: {stock[codigo][0]}")
        
        
def agregar_producto(codigo, nombre, categoria, marca, precio, unidades):
    if codigo not in productos:
        productos[codigo] = [nombre, categoria, marca, precio, True, False]
        stock[codigo] = [precio, unidades]
        print(f"producto {nombre} agregadp con codigo {codigo}")
    else:
        print(f"el producto con codigo {codigo} ya existe.")


#=============================
#validacion
#=============================

validar_precio = lambda x: isinstance(x, (int, float)) and x >= 0

validar_unidades = lambda x : isinstance(x, int) and x >= 0

validar_codigo = lambda x: isinstance(x, str) and len(x) == 4 and x[0] == 'M' and x[1:].isdigit()

validar_categoria = lambda x: isinstance(x, str) and x in ['comida', 'higiene', 'snack', 'accesorio']

validar_nombre = lambda x: isinstance(x, str) and len(x) > 0

validar_marca = lambda x: isinstance(x, str) and len(x) > 0

validar_opcion = lambda x: x in ['1', '2', '3', '4', '5', '6']

validar_busqueda = lambda x, y: validar_precio(x) and validar_precio(y) and x <= y

validar_actualizacion = lambda x, y: validar_codigo(x) and validar_precio(y)

validar_agregar = lambda x,y,z,a,b,c: validar_codigo(x) and validar_nombre(y) and validar_categoria(z)

validar_eliminar = lambda x: validar_codigo(x)

validar_salida = lambda x: x == '6'

validar_busqueda_categoria = lambda x: validar_categoria(x)

validar_busqueda_precio = lambda x, y,: validar_precio(x) and validar_precio(y) and x <=y

validar_actualizar_precio = lambda x, y: validar_codigo(x) and validar_precio(y)

validar_agregar_producto = lambda x, y, z,a,b,c: validar_codigo(x) and validar_nombre(y) and validar_categoria(z) and validar_marca(a) and validar_precio(b) and validar_unidades(c)

validar_eliminar_producto = lambda x: validar_codigo(x)

validar_salida_menu = lambda x: x == '6'

#============================
#menu principal
#============================
while true:
    print("\n menu principal" )
    print("1.unidades por categoria")
    print("2.busqueda de productos por categoria")
    print("3.actualizar precio del producto")
    print("4.agregar precio del producto")
    print("5.eliminar producto")
    print("6.salir")
    

    opcion = input("elige una opcion: ")

    if opcion == "1":
        categoria = input("ingresa la categoria: ")
        total = unidades_categoria(categoria)
        print(f"total de unidades en la categoria {categoria}: {total}")
    elif opcion == "2":
        print("saliendo...")
        break
    else:
        print("opcion invalida. por favor, intenta de nuevo.")