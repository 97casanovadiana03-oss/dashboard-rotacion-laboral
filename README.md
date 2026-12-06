# Dashboard interactivo de rotación laboral

## Descripción del proyecto

Este proyecto desarrolla un dashboard interactivo utilizando Python y Streamlit para analizar la rotación laboral de los empleados, a partir del conjunto de datos **IBM HR Analytics Employee Attrition & Performance**.

El objetivo es identificar comportamientos y factores asociados con la salida de los empleados, mediante indicadores, filtros y visualizaciones que faciliten la interpretación de los resultados.

## Herramientas utilizadas

- Python
- Pandas
- Matplotlib
- Seaborn
- Streamlit
- Plotly
- SciPy

## Principales hallazgos

1. La tasa general de rotación laboral es del 16,12 %.
2. Los empleados que realizan horas extras presentan una tasa de rotación del 30,53 %.
3. Los empleados que no realizan horas extras presentan una tasa de rotación del 10,44 %.
4. El ingreso mensual promedio de los empleados que se retiraron es inferior al de quienes permanecen en la empresa.
5. La antigüedad promedio también es menor entre los empleados que abandonaron la organización.

## Dashboard interactivo

La aplicación se encuentra publicada en Streamlit Community Cloud.

**Enlace de acceso:**  
https://97casanovadiana03-oss-dashboard-rotacion-laboral-app-304z1q.streamlit.app/

## Captura del dashboard

En esta sección se presenta una evidencia visual de la aplicación desarrollada.

![Dashboard interactivo de rotación laboral](captura_dashboard.png)

## Ejecución local

1. Clonar o descargar este repositorio.
2. Instalar las dependencias:

   `pip install -r requirements.txt`

3. Ejecutar la aplicación:

   `streamlit run app.py`

## Estructura del proyecto

- `app.py`: código de la aplicación Streamlit.
- `datos/`: carpeta que contiene el conjunto de datos.
- `requirements.txt`: librerías necesarias para ejecutar el proyecto.

## Autora

**Diana Yisela Casanova Córdoba**

Universidad Nacional Abierta y a Distancia (UNAD)  
Programa: Ingeniería Industrial  
Curso: Programación para el análisis de datos  
Grupo: 28  
Fecha: 5 de diciembre de 2026
