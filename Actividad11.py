def ingresar_nombres():
    nombres=[]
    try:
        cantidad=int(input("Cuantos nombres desea ingresar?: "))
    except ValueError:
        print("El valor ingresado no es un numero")
        return []
    for _ in range(cantidad):
        nombre=input("Ingrese el nombre: ")
        nombres.append(nombre)
    return nombres
def quick_sort(lista):
    if len(lista) <= 1:
        return lista
    pivote=lista[0]
    temp1=[x for x in lista[1:] if x<pivote]
    temp2=[x for x in lista if x== pivote]
    temp3=[x for x in lista [1:] if x>pivote]
    return quick_sort(temp1) + temp2 + quick_sort(temp3)

nombres=ingresar_nombres()
if nombres:
    nombres_ordenado=quick_sort(nombres)
    print("--- Nombres Ordenados ---")
    for nombre in nombres_ordenado:
        print(nombre)

