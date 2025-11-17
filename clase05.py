import stevlib as lib

A=[]
while True:
    nombre=input("introduce nombre o escribe 'salir' para terminar:")  
    if nombre.lower()=="salir":
        break
    else:
        lib.orden(nombre,A)
        print(f"Ordenando {nombre}!")



