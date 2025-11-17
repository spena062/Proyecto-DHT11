import matplotlib.pyplot as plt
from math import log2,floor
def obtener_posiciones(vector):
    posiciones={}
    niveles=floor(log2(len(vector)))+1
    ancho=2**(niveles)

    for i, valor in enumerate(vector):
        if valor is not None:
            nivel=floor(log2(i+1))
            pos_en_nivel=i-(2**nivel-1)
            x=(pos_en_nivel+1)*ancho//(2*(nivel+1))
            y=-nivel
            posiciones[i]=(x,y)
    return posiciones

def visualizar_arbol_matpotlib(vector):
    pos=obtener_posiciones(vector)
    fig, ax=plt.subplots(figsize=(8,5))
    for i, valor in enumerate(vector):
        if valor is not None:
            x, y=pos[i]
            ax.text(x, y, str(valor), ha="center", va="center", fontsize=16,
                    bbox=dict(facecolor="white", edgecolor="black", boxstyle="circle"))
            #dibujar lineas a los hijos
            li=2*i+1
            ld=2*i+2
            if li<len(vector) and vector[li] is not None:
                xh, yh=pos[li]
                ax.plot([x, xh],[y,yh],"k-", lw=1)
            if ld<len(vector) and vector[ld] is not None:
                xh, yh=pos[ld]
                ax.plot([x, xh],[y,yh],"k-", lw=1)
    ax.axis("off")
    plt.show()


Arbol=[None]*14
print(Arbol)
#Raiz
Arbol[0]="A"
Arbol[1]="B"
Arbol[2]="C"
Arbol[3]="E"
Arbol[4]="F"
Arbol[5]="D"

visualizar_arbol_matpotlib(Arbol)