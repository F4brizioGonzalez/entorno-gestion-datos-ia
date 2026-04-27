# Pipeline de Ingesta de Datos - Abandono Escolar

## Objetivo
Este script automatiza la ingesta y limpieza inicial de datos sobre abandono escolar para su posterior uso en modelos de IA.

## Funcionalidades
- **Ingesta:** Carga de datos desde archivos CSV.
- **Trazabilidad:** Sistema de logs con ID único por ejecución (UUID).
- **Limpieza:** Eliminación de registros nulos (NaN).

## Cómo ejecutar
1. Clona el repositorio.
2. Asegúrate de tener instalada la librería `pandas`.
3. Ejecuta el script con: `python Ingesta.py`.

# Pipeline de Limpieza y Transformación de Datos - Ventas Profesionales

Este script automatiza la limpieza, tratamiento y transformación de un dataset real (`ventas_sucias.csv`) que contiene anomalías intencionales.

## 🛠️ Procesos Implementados

### 1. Ingesta y Trazabilidad (Logging)
* **Automatización:** El proceso se inicia automáticamente leyendo la fuente estructurada.
* **Trazabilidad:** Se utiliza el módulo `logging` para registrar cada etapa en `Logs/Trazabilidad_Limpieza.log`, permitiendo auditar el éxito o errores críticos durante la ejecución.

### 2. Limpieza de Datos (Data Cleaning)
* **Tratamiento de Duplicados:** Aplicación de `drop_duplicates()` para eliminar registros redundantes.
* **Normalización de Nombres:** Eliminación de caracteres especiales y tratamiento de registros vacíos como "Desconocido".
* **Validación de Rangos (Edad):** Se detectaron valores atípicos (outliers) fuera del rango biológico (0-100 años), los cuales fueron convertidos a nulos para su posterior tratamiento.
* **Imputación de Datos:** * La **Edad** se completó utilizando la **media** del grupo para mantener la distribución central.
    * El **Monto** se completó con la **mediana**, una decisión técnica robusta ante la presencia de valores extremos en las ventas.

### 3. Transformación de Datos (Data Transformation)
* **Estandarización de Categorías:** Las ciudades se normalizaron a minúsculas y los métodos de pago a formato adecuado.
* **Tratamiento de fechas:** Conversión de la columna `fecha_compra` a objetos `datetime`, utilizando `dayfirst=True` y `format='mixed'` para manejar la inconsistencia de formatos en el archivo fuente.
* **Optimización de Tipos:** Conversión final de la edad a tipo entero (`int`) para eficiencia de almacenamiento.

## 💡 Justificación Técnica de Decisiones

1. **Uso de Media vs Mediana:** Se utilizó la media para la edad debido a una distribución relativamente uniforme, mientras que para el monto de venta se prefirió la mediana, ya que es menos sensible a valores atípicos que podrían sesgar el análisis financiero.
2. **Conversión de Fechas:** Sin la transformación a `datetime`, es imposible realizar un análisis adecuado de la columna fecha_compra.