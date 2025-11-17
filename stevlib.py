def orden(aux,A):
    A.append(aux.lower())
    for i in range(len(A)-1,0,-1):
        for j in range(i):
            if A[j]>A[j+1]:
                tem=A[j]
                A[j]=A[j+1]
                A[j+1]=tem
    print(A)

def modificarfile(nombre):
    AUX=[]
    with open (nombre,'r')as File:
        dato=input("Digite dato a modificar:")
        for i in File:
            line=i.strip()
            if line==dato:
                aux1=input("digite nuevo dato:")
                AUX.append(aux1)
            else:
                AUX.append(i.strip())

    with open(nombre,'w') as File:
        for i in range(0,len(AUX),1):
            temp=AUX[i]
            File.write(temp+'\n')

def eliminarFile(nombre):
    AUX=[]
    with open (nombre,'r')as File:
        dato=input("Digite dato a eliminar:")
        for i in File:
            line=i.strip()
            if line!=dato:
                AUX.append(i.strip())