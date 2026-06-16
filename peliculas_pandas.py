import pandas as pd

# ===== 1. LEER EL ARCHIVO PELICULAS.CSV =====
print("=" * 60)
print("1. LEYENDO ARCHIVO")
print("=" * 60)
print("Leyendo archivo peliculas.csv...")
df = pd.read_csv("peliculas.csv")
print(f"Se cargaron {len(df)} películas\n")

# ===== 2. EXTRAER Y TRANSFORMAR DATOS =====
print("=" * 60)
print("2. EXTRAYENDO Y TRANSFORMANDO DATOS")
print("=" * 60)

# Crear DataFrame con columnas seleccionadas
print("Creando nuevo DataFrame con columnas: título, género, calificación")
df_nuevo = df[["titulo", "genero", "calificacion"]].copy()

# Crear columna "clasicas"
print("Creando columna 'clasicas' (películas antes de 1995)")
df_nuevo["clasicas"] = df["anio"] < 1995
df_nuevo["clasicas"] = df_nuevo["clasicas"].map({True: "si es clasica", False: "No es clasica"})

# Crear columna "Apreciacion"
print("Creando columna 'Apreciacion'\n")
def Apreciacion(c):
    if c > 8.5:
        return "Excelente"
    elif c >= 7.0:
        return "Buena"
    elif c >= 5.0:
        return "Regular"
    elif c >= 3.0:
        return "Mala"
    else:
        return "Pesima"
    
df_nuevo["Apreciacion"] = df_nuevo["calificacion"].apply(Apreciacion)

# Mostrar resultado
print("Primeras 10 películas transformadas:")
print(df_nuevo.head(10))
print()

# Exportar a CSV
df_nuevo.to_csv("peliculas_nuevas_columnas.csv", index=False)
print("✓ Archivo 'peliculas_nuevas_columnas.csv' creado\n")

# ===== 3. ANALIZAR DATOS =====
print("=" * 60)
print("3. ANALIZANDO DATOS")
print("=" * 60)

# Calcular cantidad de películas por género
print("\nCantidad de películas por género:")
cantidad_por_genero = df_nuevo.groupby("genero").size()
print(cantidad_por_genero)

# Calcular promedio de calificación por género
print("\nPromedio de calificación por género:")
promedio_por_genero = df_nuevo.groupby("genero")["calificacion"].mean()
print(promedio_por_genero.round(2))

# Crear DataFrame de análisis
df_analisis = pd.DataFrame({
    "Cantidad": cantidad_por_genero,
    "Promedio_Calificacion": promedio_por_genero.round(2)
})

print("\nDataFrame de análisis:")
print(df_analisis)

# Exportar a Excel
df_analisis.to_excel("analisis_peliculas.xlsx")
print("\nArchivo 'analisis_peliculas.xlsx' creado")

print("\n" + "=" * 60)
print("PROCESO COMPLETADO")
print("=" * 60)