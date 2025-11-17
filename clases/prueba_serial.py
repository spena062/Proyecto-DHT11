import serial, time

ser = serial.Serial("COM7", 9600, timeout=1)
time.sleep(2)
print("Conectado al Arduino...\n")

while True:
    try:
        line = ser.readline().decode().strip()
        if line:
            print("Datos recibidos:", line)
    except KeyboardInterrupt:
        print("\nPrograma detenido.")
        break
