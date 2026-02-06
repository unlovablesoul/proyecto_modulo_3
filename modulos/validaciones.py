#En base a los productos que manejamos, vamos a validar lo siguiente: que el precio y el stock no pueden ser negativos y ademas que la categoria no puede quedar vacia

def validar_precio(precio):
    if precio <= 0:
        print('Error: El precio debe ser mayor a 0')
        return False
    return True

def validar_stock(stock):
    if stock <0:
        print('Error: El stock no puede ser negativo')
        return False
    return True

def validar_categoria(categoria):
    if categoria.strip() == '':
        print('Error: La categoria no puede ser vacia')
        return False
    return True
