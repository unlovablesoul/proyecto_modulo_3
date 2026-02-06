#Primero se cargarán los módulos para cargar producto
from modulos.datos_basicos import cargar_producto

#Ahora los modulos de validacion
from modulos.validaciones import validar_precio, validar_stock, validar_categoria

from modulos.menu import mostrar_menu

from modulos.gestion_datos import listar_productos, buscar_producto, eliminar_producto

from modulos.funciones_utiles import mensaje_bienvenida, despedirse

#print basico para dar inicio al programa 
mensaje_bienvenida()
usuario = input('Ingresa tu nombre: ')
print(f'Bienvenido/a {usuario}')

#Aqui se guardaran los productos
productos = []
nombres_productos = set()

while True:
    mostrar_menu()
    opcion = input('Seleccione una opción: ')

#en esta parte hubo ayudita
    if opcion == '1':
        producto = cargar_producto(nombres_productos)
        if producto is not None:
            productos.append(producto)
            nombres_productos.add(producto['nombre'].lower())
            print('Instrumento agregado correctamente.')

    elif opcion == '2':
        listar_productos(productos)

    elif opcion == '3':
        nombre = input('Ingrese nombre del instrumento a buscar: ')
        buscar_producto(productos, nombre)

    elif opcion == '4':
        nombre = input('Ingrese nombre del instrumento a eliminar: ')
        eliminar_producto(productos, nombre)

    elif opcion == '5':
        despedirse(usuario)
        break

    else:
        print('Opción inválida. Intente nuevamente.')
