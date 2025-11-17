import pandas as pd
import numpy as np
import os

# Rutas y archivo
ruta_csv = "C:/Users/CARLOS PEÑA/Documents/Proyecto DHT11/" #Encuentra ruta donde estan los archivos
nombre_csv = "temp_y_hum_10000_2025-10-20_22-19-52.csv" #Documento con datos de temperatura y humedad
archivo = os.path.join(ruta_csv, nombre_csv)

if not os.path.exists(archivo): #detecta si existe el archivo
    raise FileNotFoundError(f"No se encontró el archivo:\n{archivo}\nVerifica el nombre y la ruta.")

print(f"✅ Archivo detectado:\n{archivo}\n")

# Cargar datos
datos = pd.read_csv(archivo, encoding='latin1')
print("✅ Datos cargados correctamente.\nPrimeras filas:\n")
print(datos.head())

# Limpieza
datos['Temperatura (°C)'] = pd.to_numeric(datos['Temperatura (°C)'], errors='coerce')
datos['Humedad (%)'] = pd.to_numeric(datos['Humedad (%)'], errors='coerce')
datos = datos.dropna()

# Construcción del modelo (X, y)
X = np.column_stack((
    np.ones(len(datos)),    #Intercepto
    datos['Temperatura (°C)'],
    datos['Humedad (%)']
))

y = (
    0.3 * datos['Temperatura (°C)'] +
    0.2 * datos['Humedad (%)'] +
    5 +
    np.random.normal(0, 1, len(datos))
)

# Cálculo de coeficientes (fórmula normal)
XtX = X.T @ X
XtX_inv = np.linalg.inv(XtX)
XtY = X.T @ y
beta = XtX_inv @ XtY

print("\n📘 Coeficientes del modelo:")
print(f"β₀ (intercepto): {beta[0]:.4f}")
print(f"β₁ (temperatura): {beta[1]:.4f}")
print(f"β₂ (humedad): {beta[2]:.4f}")

print("\n📈 Ecuación del modelo:")
print(f"Toneladas ≈ {beta[0]:.3f} + {beta[1]:.3f}×Temperatura + {beta[2]:.3f}×Humedad")

#Cálculo del R² para ver si es viable el modelo
y_pred = X @ beta
y_mean = np.mean(y)

SSR = np.sum((y - y_pred)**2)
SST = np.sum((y - y_mean)**2)

R2 = 1 - (SSR / SST)

print(f"\n🔎 R² del modelo: {R2:.4f}")

#Predicción para un municipio
print("\n--- Estimación para un municipio ---")
temp = float(input("🌡️ Ingresa la temperatura promedio (°C): "))
hum = float(input("💧 Ingresa la humedad promedio (%): "))

toneladas_pred = beta[0] + beta[1]*temp + beta[2]*hum
print(f"\n🌾 Producción estimada de arroz: {toneladas_pred:.2f} toneladas")

#Guarda predicción sin sobrescribir el anterior
salida = pd.DataFrame([{
    "Temperatura": temp,
    "Humedad": hum,
    "Produccion_estimada_toneladas": toneladas_pred
}])

archivo_salida = os.path.join(ruta_csv, "prediccion_arroz.csv")

if os.path.exists(archivo_salida):
    salida.to_csv(archivo_salida, mode='a', header=False, index=False)
    print("\n📌 Nuevos datos agregados a 'prediccion_arroz.csv'")
else:
    salida.to_csv(archivo_salida, index=False)
    print("\n💾 Archivo creado: 'prediccion_arroz.csv'")
