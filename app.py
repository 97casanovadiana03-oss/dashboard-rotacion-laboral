import streamlit as st
import pandas as pd

# Configuración de la página
st.set_page_config(
    page_title="Dashboard de Rotación Laboral",
    page_icon="📊",
    layout="wide"
)

# Título principal
st.title("Análisis de Rotación Laboral")
st.subheader("Dashboard interactivo - IBM HR Analytics")

st.write(
    "Este dashboard permite explorar los factores relacionados "
    "con la rotación de los empleados."
)

# Cargar la base de datos
df = pd.read_csv("datos/WA_Fn-UseC_-HR-Employee-Attrition.csv")
# Filtros del dashboard
st.sidebar.header("Filtros")

departamentos = ["Todos"] + sorted(df["Department"].unique().tolist())

departamento_seleccionado = st.sidebar.selectbox(
    "Selecciona un departamento:",
    departamentos
)

if departamento_seleccionado == "Todos":
    df_filtrado = df.copy()
else:
    df_filtrado = df[df["Department"] == departamento_seleccionado]
# Filtro numérico de antigüedad
antiguedad = st.sidebar.slider(
    "Antigüedad en la empresa (años):",
    min_value=int(df["YearsAtCompany"].min()),
    max_value=int(df["YearsAtCompany"].max()),
    value=(int(df["YearsAtCompany"].min()), int(df["YearsAtCompany"].max()))
)

df_filtrado = df_filtrado[
    df_filtrado["YearsAtCompany"].between(antiguedad[0], antiguedad[1])
]

# Mostrar información general
st.write("### Información general de la base de datos")


# Calcular indicadores con los datos filtrados
total_empleados = len(df_filtrado)
empleados_retirados = (df_filtrado["Attrition"] == "Yes").sum()
empleados_activos = (df_filtrado["Attrition"] == "No").sum()

if total_empleados > 0:
    tasa_rotacion = (empleados_retirados / total_empleados) * 100
else:
    tasa_rotacion = 0

# Mostrar indicadores
st.write("## Indicadores principales")

col1, col2, col3, col4 = st.columns(4)

col1.metric("Total de empleados", total_empleados)
col2.metric("Empleados retirados", empleados_retirados)
col3.metric("Empleados activos", empleados_activos)
col4.metric("Tasa de rotación", f"{tasa_rotacion:.2f}%")

# Gráfico de distribución de rotación
st.write("## Distribución de empleados según rotación")

datos_rotacion = df_filtrado["Attrition"].value_counts().reset_index()
datos_rotacion.columns = ["Estado", "Cantidad"]

st.bar_chart(
    datos_rotacion,
    x="Estado",
    y="Cantidad",
    color="Estado"
)
# Tasa de rotación por departamento
st.write("## Tasa de rotación por departamento")

rotacion_departamento = (
    df_filtrado.groupby("Department")["Attrition"]
    .apply(lambda x: (x == "Yes").mean() * 100)
    .reset_index()
)

rotacion_departamento.columns = ["Departamento", "Tasa de rotación (%)"]

st.bar_chart(
    rotacion_departamento,
    x="Departamento",
    y="Tasa de rotación (%)"
)
# Ingreso mensual promedio según rotación
st.write("## Ingreso mensual promedio según rotación")

ingreso_rotacion = (
    df_filtrado.groupby("Attrition")["MonthlyIncome"]
    .mean()
    .reset_index()
)

ingreso_rotacion.columns = ["Estado de rotación", "Ingreso mensual promedio"]

st.bar_chart(
    ingreso_rotacion,
    x="Estado de rotación",
    y="Ingreso mensual promedio"
)
# Exploración de datos
st.write("## Exploración de datos")

st.write("A continuación se presentan los registros según los filtros seleccionados.")

st.dataframe(df_filtrado, use_container_width=True)

# Estadísticas descriptivas
st.write("### Estadísticas descriptivas")

col1, col2, col3 = st.columns(3)

col1.metric(
    "Promedio de ingreso mensual",
    f"${df_filtrado['MonthlyIncome'].mean():,.2f}" if len(df_filtrado) > 0 else "$0"
)

col2.metric(
    "Desviación estándar del ingreso",
    f"${df_filtrado['MonthlyIncome'].std():,.2f}" if len(df_filtrado) > 1 else "$0"
)

col3.metric(
    "Cantidad de registros",
    len(df_filtrado)
)
# Validación estadística
st.write("## Validación estadística")
st.write("### Asociación entre horas extras y rotación laboral")

from scipy.stats import chi2_contingency

tabla = pd.crosstab(
    df_filtrado["OverTime"],
    df_filtrado["Attrition"]
)

if tabla.shape[0] == 2 and tabla.shape[1] == 2:
    chi2, p_valor, grados_libertad, frecuencias_esperadas = chi2_contingency(tabla)

    col1, col2 = st.columns(2)

    col1.metric("Estadístico chi-cuadrado", f"{chi2:.4f}")
    col2.metric("Valor p", f"{p_valor:.6f}")

    if p_valor < 0.05:
        st.success(
            "Existe una asociación estadísticamente significativa "
            "entre las horas extras y la rotación laboral."
        )
    else:
        st.info(
            "No se encontró evidencia estadística suficiente "
            "de una asociación entre las variables."
        )

    st.write(
        "Esta prueba permite identificar si existe una asociación "
        "entre las variables, pero no demuestra que las horas extras "
        "sean la causa de la rotación laboral."
    )
else:
    st.warning(
        "No hay suficientes categorías en los datos filtrados "
        "para realizar la prueba chi-cuadrado."
    )
# Hallazgos e interpretación
st.write("## Hallazgos e interpretación")

st.markdown("""
### ¿Qué analicé?

Se analizaron los datos de 1.470 empleados de una empresa,
con el propósito de identificar factores relacionados con la
rotación laboral. Se tuvieron en cuenta variables como el
departamento, la antigüedad, el ingreso mensual y las horas extras.

### ¿Qué encontré?

En el conjunto de datos completo, 237 empleados dejaron la empresa,
lo que representa una tasa de rotación del 16,12 %. También se
identificó que los empleados que realizan horas extras presentan
una mayor proporción de retiros que quienes no las realizan.

El ingreso mensual promedio y la antigüedad también muestran
diferencias entre los empleados que permanecen y quienes se retiran.

### ¿Qué significa?

Estos resultados muestran que existen características laborales
que están asociadas con la rotación. La relación entre las horas
extras y los retiros merece especial atención, aunque los resultados
no permiten afirmar que las horas extras sean la causa directa
de las renuncias.

### ¿Qué se recomendaría?

Se recomienda revisar la distribución de las cargas laborales,
analizar las condiciones de los empleados que realizan horas extras
y fortalecer las estrategias de bienestar y permanencia del talento
humano. También es importante hacer seguimiento periódico a los
indicadores para identificar cambios en la rotación.
""")
# Exploración de datos
st.write("---")
st.header("Exploración de datos")

st.write("Consulta los registros de empleados según los filtros seleccionados.")

st.dataframe(df_filtrado, use_container_width=True)

# Estadísticas descriptivas
st.subheader("Estadísticas de los datos filtrados")

col1, col2, col3 = st.columns(3)

col1.metric(
    "Cantidad de registros",
    len(df_filtrado)
)

col2.metric(
    "Ingreso mensual promedio",
    f"${df_filtrado['MonthlyIncome'].mean():,.2f}" if len(df_filtrado) > 0 else "$0"
)

col3.metric(
    "Desviación estándar del ingreso",
    f"${df_filtrado['MonthlyIncome'].std():,.2f}" if len(df_filtrado) > 1 else "$0"
)
# Visualizaciones
st.write("---")
st.header("Visualizaciones")

st.subheader("Distribución de empleados según rotación")

conteo_rotacion = df_filtrado["Attrition"].value_counts()

st.bar_chart(conteo_rotacion)
st.subheader("Rotación laboral según horas extras")

rotacion_horas = pd.crosstab(
    df_filtrado["OverTime"],
    df_filtrado["Attrition"]
)

st.bar_chart(rotacion_horas)
st.subheader("Ingreso mensual promedio según rotación")

ingreso_rotacion = df_filtrado.groupby("Attrition")["MonthlyIncome"].mean()

st.bar_chart(ingreso_rotacion)
# Validación estadística
st.write("---")
st.header("Validación estadística")

from scipy.stats import chi2_contingency

tabla_chi2 = pd.crosstab(
    df_filtrado["OverTime"],
    df_filtrado["Attrition"]
)

if tabla_chi2.shape == (2, 2):
    chi2, p_valor, grados_libertad, frecuencias = chi2_contingency(tabla_chi2)

    st.write(f"**Estadístico Chi-cuadrado:** {chi2:.4f}")
    st.write(f"**Valor p:** {p_valor:.10f}")

    if p_valor < 0.05:
        st.success("Existe una asociación estadísticamente significativa entre las horas extras y la rotación laboral.")
    else:
        st.info("No se encontró una asociación estadísticamente significativa entre las horas extras y la rotación laboral.")
else:
    st.warning("No hay suficientes categorías en los datos filtrados para realizar la prueba.")
