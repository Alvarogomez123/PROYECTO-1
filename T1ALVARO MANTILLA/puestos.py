class Puesto:
    def __init__(self,codigo,descripcion,area,plazas,sueldo):
        self.codigo=codigo
        self.descripcion=descripcion
        self.area=area
        self.plazas=plazas
        self.sueldo=sueldo


puestos=[]

#--------------------------------

def agregar():
    codigo=int(input("Codigo: "))
    descripcion=input("Descripcion: ")
    area=input("Area: ")
    plazas=int(input("Plazas: "))
    sueldo=float(input("Sueldo: "))

    if len(descripcion)<3 or len(area)<3:
        print("Texto invalido")
        return

    if codigo<=0 or plazas<=0 or sueldo<=0:
        print("Numeros invalidos")
        return

    # busqueda lineal
    for p in puestos:
        if p.codigo==codigo or p.descripcion==descripcion or p.area==area:
            print("Ya existe")
            return

    puestos.append(Puesto(codigo,descripcion,area,plazas,sueldo))
    print("Registrado")


#--------------------------------

def mostrar():
    for p in puestos:
        print(p.codigo,p.descripcion,p.area,p.plazas,p.sueldo)


#--------------------------------

def borrar():

    codigo=int(input("Codigo a borrar: "))

    # burbuja mayor a menor por codigo
    for i in range(len(puestos)-1):
        for j in range(len(puestos)-1-i):
            if puestos[j].codigo<puestos[j+1].codigo:
                aux=puestos[j]
                puestos[j]=puestos[j+1]
                puestos[j+1]=aux

    # busqueda lineal
    for i in range(len(puestos)):
        if puestos[i].codigo==codigo:
            puestos.pop(i)
            print("Eliminado")
            return

    print("No existe")


#--------------------------------

def buscarSueldo():

    # insercion mayor a menor
    for i in range(1,len(puestos)):
        x=puestos[i]
        j=i-1

        while j>=0 and puestos[j].sueldo<x.sueldo:
            puestos[j+1]=puestos[j]
            j-=1

        puestos[j+1]=x

    buscado=float(input("Sueldo: "))

    # binaria
    izq=0
    der=len(puestos)-1
    pos=-1

    while izq<=der:
        m=(izq+der)//2

        if puestos[m].sueldo==buscado:
            pos=m
            break
        elif buscado>puestos[m].sueldo:
            der=m-1
        else:
            izq=m+1

    if pos==-1:
        print("No encontrado")
        return

    i=pos
    while i>=0 and puestos[i].sueldo==buscado:
        i-=1
    i+=1

    while i<len(puestos) and puestos[i].sueldo==buscado:
        p=puestos[i]
        print(p.codigo,p.descripcion,p.sueldo)
        i+=1


#--------------------------------

def contratar():

    monto=float(input("Monto a invertir: "))

    # seleccion por total requerido
    for i in range(len(puestos)-1):
        mayor=i
        for j in range(i+1,len(puestos)):
            if puestos[j].plazas*puestos[j].sueldo > puestos[mayor].plazas*puestos[mayor].sueldo:
                mayor=j

        aux=puestos[i]
        puestos[i]=puestos[mayor]
        puestos[mayor]=aux

    suma=0

    for p in puestos:
        costo=p.plazas*p.sueldo

        if suma+costo<=monto:
            print(p.codigo,p.descripcion,costo)
            suma+=costo


#--------------------------------

while True:

    print("\n1 Agregar")
    print("2 Mostrar")
    print("3 Borrar")
    print("4 Buscar sueldo")
    print("5 Puestos contratar")
    print("6 Salir")

    op=input("Opcion: ")

    if op=="1":
        agregar()

    elif op=="2":
        mostrar()

    elif op=="3":
        borrar()

    elif op=="4":
        buscarSueldo()

    elif op=="5":
        contratar()

    elif op=="6":
        break