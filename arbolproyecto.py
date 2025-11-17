import matplotlib.pyplot as plt
from math import log2,floor
def obtener_posiciones(vector):
    posiciones={}
    niveles=floor(log2(len(vector)))+1
    ancho=6*(2**(niveles))

    for i, valor in enumerate(vector):
        if valor is not None:
            nivel=floor(log2(i+1))
            pos_en_nivel=i-(2**nivel-1)
            x=(pos_en_nivel+1)*ancho//(2*(nivel+1))
            y=-nivel*2
            posiciones[i]=(x,y)
    return posiciones

def visualizar_arbol_matplotlib(vector):
    pos=obtener_posiciones(vector)
    fig, ax=plt.subplots(figsize=(14,8))
    for i, valor in enumerate(vector):
        if valor is not None:
            x, y=pos[i]
            ax.text(x, y, str(valor), ha="center", va="center", fontsize=8,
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


Arbol=[None]*28
print(Arbol)
#Raiz
Arbol[0]="Toneladas_arroz"
Arbol[1]="Temperatura"
Arbol[2]="Humedad"
Arbol[3]="Temperatura_alta "
Arbol[4]="Temperatura_baja"
Arbol[5]="Humedad_alta"
Arbol[6]="Humedad_baja"
Arbol[7]="temp_alta+hum_alta"
Arbol[9]="temp_baja+hum_baja"
Arbol[11]="hum_alta+temp_baja"
Arbol[13]="hum_baja+temp_alta"
Arbol[15]="produccion_alta"
Arbol[19]="produccion_media"
Arbol[23]="produccion_media"
Arbol[27]="produccion_baja"

visualizar_arbol_matplotlib(vector=Arbol)