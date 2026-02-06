categorias = ('Cuerdas', 'Percusión', 'Teclados', 'Vientos', 'Audio')

def listar_productos(productos):
    if not productos:
        print('No hay instrumentos registrados.')
        return

#aqui en esta parte pedi ayudita extra para poder entender bien la sintaxis de como queria que se viera el programa
    print('\nInstrumentos disponibles:')
    for p in productos:
        print(f"~ {p['nombre']} | ${p['precio']} | Stock: {p['stock']} | {p['categoria']}")


def buscar_producto(productos, nombre_buscar):
    for p in productos:
        if p['nombre'].lower() == nombre_buscar.lower():
            print('\nInstrumento encontrado:')
            print(p)
            return
    print("Instrumento no encontrado.")


def eliminar_producto(productos, nombre_eliminar):
    for p in productos:
        if p['nombre'].lower() == nombre_eliminar.lower():
            productos.remove(p)
            print('Instrumento eliminado correctamente.')
            return
    print('No se encontró el instrumento.')
