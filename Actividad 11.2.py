def ingresar_estudiantes():
    estudiantes={}
    try:
        cantidad=int(input("Cuantos estudiantes desea ingresar?: "))
    except ValueError:
        print("El valor ingresado no es un numero")
        return {}
    for _ in range(cantidad):
        carnet=int(input("Ingrese el numero de carnet: "))
        if carnet in estudiantes:
            print("El estudiante ya existe")
            continue
        nombre=input("Ingrese el nombre: ")
        estudiantes[carnet]={
            "nombre":nombre
        }

    return estudiantes
def quick_sort(lista):
    if len(lista) <= 1:
        return lista
    pivote=lista[0]
    temp1=[x for x in lista[1:] if x<pivote]
    temp2=[x for x in lista if x== pivote]
    temp3=[x for x in lista [1:] if x>pivote]
    return quick_sort(temp1) + temp2 + quick_sort(temp3)

estudiantes=ingresar_estudiantes()
if estudiantes:
    lista_carnets=list(estudiantes.keys())
    carnets=quick_sort(lista_carnets)
    print("\n___Estudiantes ordenados por carnet___")
    print("Carnet - Nombre ")
    for carnet in carnets:
        print(f"{carnet}       {estudiantes[carnet]['nombre']}")
