import pandas as pd

print("=" * 60)
print("1. LEYENDO ARCHIVO")
print("=" * 60)
print("Leyendo archivo peliculas.csv...")
df = pd.read_csv("peliculas.csv")
print(f"Se cargaron {len(df)} películas\n")

#crear DataFrame con las columnas seleccionadas
print("Creando nuevo DataFrame con columnas: título, género, calificación") #para guiarme
df_nuevo = df[["titulo", "genero", "calificacion"]].copy()
df_nuevo = df_nuevo.rename(columns={"calificacion": "calificacion_imdb"})

#columna"clasicas"
print("Creando columna 'clasicas' (películas antes de 1995)")
df_nuevo["clasicas"] = df["anio"] < 1995
df_nuevo["clasicas"] = df_nuevo["clasicas"]

#columna "Apreciacion"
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
    
df_nuevo["Apreciacion"] = df_nuevo["calificacion_imdb"].apply(Apreciacion)

#mostrar resultado
print("resultado con las nuevas columnas:")
print(df_nuevo.head(10))
print()

#nuevo archivo csv
df_nuevo.to_csv("peliculas_nuevas_columnas.csv", index=False)
print("Archivo 'peliculas_nuevas_columnas.csv' creado\n")

#calcular cantidad de películas por género
print("\nCantidad de películas por género:")
cantidad_por_genero = df_nuevo.groupby("genero").size()
print(cantidad_por_genero)

#calcular promedio de calificación por género
print("\nPromedio de calificación por género:")
promedio_por_genero = df_nuevo.groupby("genero")["calificacion_imdb"].mean()
print(promedio_por_genero.round(2))

#crear DataFrame de análisis
df_analisis = pd.DataFrame({
    "Promedio_Calificacion": promedio_por_genero.round(2),
    "Cantidad_peliculas": cantidad_por_genero
})

print("\nDataFrame de análisis:")
print(df_analisis)

#exportar a Excel
df_analisis.to_excel("Analisis_peliculas.xlsx")
print("\nArchivo 'Analisis_peliculas.xlsx' creado")

print("\n" + "=" * 60)
print("PROCESO COMPLETADO")
print("=" * 60)