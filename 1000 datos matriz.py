import numpy as np

#Cargar los datos 
datos = np.loadtxt("temp_y_hum_10000_2025-10-13_10-24-44.csv", delimiter=",", skiprows=1, usecols=(1, 2))

#Convertir a float16 
datos = datos.astype(np.float16)

#Crear la matriz de 10000x10000 repitiendo los valores
valores = datos.flatten()
matriz = np.resize(valores, (10000, 10000)).astype(np.float16)

print("Matriz creada:", matriz.shape, matriz.dtype)

#Crear la transpuesta
transpuesta = matriz.T

#Multiplicar ambas matrices (usando float32 para evitar desbordamiento)
print("Multiplicando, espera unos minutos por favor...")
resultadofinal = np.dot(matriz.astype(np.float32), transpuesta.astype(np.float32))

print("✅ Multiplicación completada")
print(f"Resultado: {resultadofinal.shape}, dtype={resultadofinal.dtype}")

#Guardar el resultado en un archivo CSV
print("Guardando resultado en 'resultado.csv'...")
np.savetxt("resultado.csv", resultadofinal, delimiter=",", fmt="%.3f")

print("✅ Archivo 'resultado.csv' guardado correctamente")