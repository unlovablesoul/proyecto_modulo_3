#Se carga el modulo de validaciones
from modulos.validaciones import validar_precio, validar_stock, validar_categoria
from modulos.gestion_datos import categorias

def cargar_producto():
    # Aspectos básicos para un producto
    #Ademas de llamar a las funciones validadoras, usaremos un if para comprobrar que no esten vacios los campos
    nombre = input("Ingrese nombre del producto: ")
    if nombre == '':
        print('Error: El nombre no puede estar vacio')
        return None

    precio = float(input("Ingrese precio del producto: "))
    if precio == '':
        print('Error: El precio no puede estar vacio')
        return None
    if not validar_precio(precio):
        return None
    
    stock = int(input("Ingrese stock del producto: "))
    if stock == '':
        print('Error: El stock no puede quedar vacio')
        return None
    if not validar_stock(stock):
        return None
    print("\nCategorías disponibles:")
    for c in categorias:
        print(f"~ {c}")
    
    categoria = input("Ingrese categoría del producto: ")
    if categoria =='':
        print('Error: Categoria no puede quedar vacia')
        return None
    if categoria not in categorias:
        print("Error: categoría no válida")
        return None
    if not validar_categoria(categoria):
        return None

    producto = {
        "nombre": nombre,
        "precio": precio,
        "stock": stock,
        "categoria": categoria
    }

    return producto
