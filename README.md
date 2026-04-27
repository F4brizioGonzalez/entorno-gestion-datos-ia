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