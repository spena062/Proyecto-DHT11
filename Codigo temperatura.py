import serial
import time
import matplotlib.pyplot as plt
import matplotlib.animation as animation
import csv
from collections import deque
import datetime
import os

#Configuración del puerto y velocidad
arduino_port = "COM7"
baud_rate = 9600

#Intentar conectar al Arduino
try:
    ser = serial.Serial(arduino_port, baud_rate, timeout=1)
    time.sleep(2)
    print(f"✅ Conectado al puerto {arduino_port}")
except serial.SerialException:
    print(f"❌ Error: no se pudo conectar al puerto {arduino_port}. Verifica conexión o número de COM.")
    exit()

#Variables y configuración 
max_datos = 20           #Mostrar solo los últimos 20 datos
limite_datos = 10000     #Guardar 10 000 lecturas
datos_guardados = 0

temps = deque(maxlen=max_datos)
hums = deque(maxlen=max_datos)
tiempos = deque(maxlen=max_datos)

#Crear carpeta y archivo CSV
carpeta = os.path.expanduser("~/Documents")
fecha_actual = datetime.datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
nombre_archivo = os.path.join(carpeta, f"temp_y_hum_10000_{fecha_actual}.csv")

archivo_csv = open(nombre_archivo, "w", newline="")
writer = csv.writer(archivo_csv)
writer.writerow(["Hora", "Temperatura (°C)", "Humedad (%)"])
print(f"📁 Archivo creado: {nombre_archivo}")

#Configurar las gráficas
fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(8, 6))
fig.suptitle("Lecturas DHT11 - Temperatura y Humedad (últimos 20 datos)", fontsize=12)

def actualizar(frame):
    global datos_guardados

    try:
        linea = ser.readline().decode("utf-8").strip()
        if linea and "," in linea:
            temp_str, hum_str = linea.split(",")
            temp = float(temp_str)
            hum = float(hum_str)
            hora = datetime.datetime.now().strftime("%H:%M:%S")

            temps.append(temp)
            hums.append(hum)
            tiempos.append(hora)

            #Guardar datos en archivo
            writer.writerow([hora, temp, hum])
            datos_guardados += 1

            if datos_guardados % 1000 == 0:
                print(f"📊 Datos guardados: {datos_guardados}")

            #Actualizar gráficas
            ax1.clear()
            ax2.clear()

            # Gráfica de temperatura (roja)
            ax1.bar(range(len(temps)), temps, color='red')
            ax1.set_title("Temperatura (°C)")
            ax1.set_ylabel("°C")
            ax1.set_xticks(range(len(tiempos)))
            ax1.set_xticklabels(list(tiempos), rotation=45, ha='right')
            ax1.grid(True, linestyle="--", alpha=0.5)

            # Gráfica de humedad (azul)
            ax2.bar(range(len(hums)), hums, color='blue')
            ax2.set_title("Humedad (%)")
            ax2.set_ylabel("%")
            ax2.set_xticks(range(len(tiempos)))
            ax2.set_xticklabels(list(tiempos), rotation=45, ha='right')
            ax2.grid(True, linestyle="--", alpha=0.5)

            plt.tight_layout(rect=[0, 0.03, 1, 0.95])

            #Detener cuando llegue a 10 000 datos
            if datos_guardados >= limite_datos:
                print(f"\n✅ Se alcanzaron las {limite_datos} lecturas.")
                print(f"💾 Datos guardados en: {nombre_archivo}")
                ani.event_source.stop()
                ser.close()
                archivo_csv.close()
                plt.close(fig)

    except Exception as e:
        print("⚠️ Error leyendo datos:", e)

# --- Animación ---
ani = animation.FuncAnimation(fig, actualizar, interval=500)
plt.show()