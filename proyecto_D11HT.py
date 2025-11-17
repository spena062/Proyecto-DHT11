temper=[]
hum=[]
tiempo=[]
with open('dht11.txt','r') as file:
    for i in file:
        line=i.strip()
        if line:
            partes=line.split(',')
            if len(partes)==3:
                try:
                    tiempo.append(partes[0])
                    hum.append(float(partes[1]))
                    temper.append(float)
                except:
                    print("Error")
    print(tiempo[:220])
    print(hum[:220])
    print(temper[:220])

#cargar datos matriz
x=[]
x.append(hum)
print(x)
x.append(temper)
print(x)
x.append(tiempo)
print(x)

#mostar
print(len(x))
for i in range(0,len(hum),1):
    for j in range (0,2,1):
        print(x[j][i])
    print("\n")
print(x[1][3])

x=[[]]
for i in range(0,len(hum),1):
    x[i][0]=hum[i]

#intercambio
x=[]
temper=[]
for i in range(0,len(hum),1):
    temper.append(hum[i])
    temper.append(temper[i])
    x.append(temper)
    temper=[]
print (x)
print(x[10000][0])