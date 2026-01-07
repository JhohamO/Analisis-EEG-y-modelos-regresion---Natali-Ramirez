# Análisis EEG y modelos de regresión  
**Trabajo de grado – Natalí Ramírez**

Este repositorio contiene los scripts utilizados para el **preprocesamiento de archivos EEG**, el **cálculo de métricas de asimetría frontal (FAA)** y la **realización de análisis estadísticos inferenciales mediante regresiones**. El flujo completo va desde la corrección de archivos crudos hasta la estimación de modelos explicativos para la discusión del trabajo de grado.

---

## Estructura del repositorio

El análisis se divide en tres etapas principales, cada una implementada en un script independiente:

---

## 1. `Correccion_nombres_vhdr.py`

### Corrección de rutas internas en archivos BrainVision (`.vhdr`)

Este script se encarga de corregir automáticamente las referencias internas a los archivos `.eeg` y `.vmrk` dentro de los archivos `.vhdr`, las cuales suelen romperse cuando los datos son movidos de carpeta.

**Qué hace el script:**
- Lee todos los archivos `.vhdr` contenidos en la carpeta `Datos_originales/`.
- Modifica las líneas `DataFile` y `MarkerFile` para que apunten correctamente a los archivos asociados.
- Sobrescribe cada archivo `.vhdr` con las rutas corregidas.

**Objetivo:**  
Garantizar que los archivos EEG puedan ser leídos correctamente en **MNE** sin errores de referencia.

---

## 2. `FAA_Natali.py`

### Cálculo de asimetría frontal (FAA) a partir de EEG limpio

Este script procesa archivos EEG ya preprocesados (`.fif`) para extraer métricas de **asimetría frontal alfa**, que posteriormente son usadas como variables predictoras en los modelos estadísticos.

**Qué hace el script:**
- Lee archivos `.fif` desde la carpeta `Archivos_limpios/`.
- Elimina canales auxiliares.
- Calcula la densidad espectral de potencia (PSD) usando el método de **Welch**.
- Extrae potencia en banda alfa (8–13 Hz).
- Calcula índices de asimetría frontal (FAA) para los pares:
  - Fp1–Fp2  
  - F7–F8  
  - F3–F4
- Maneja casos con canales marcados como malos.
- Guarda los resultados en un archivo Excel (`FAA_TBR_Todos_256.xlsx`).

**Objetivo:**  
Obtener variables neurofisiológicas cuantitativas que representen la asimetría frontal y puedan integrarse con variables psicológicas y fisiológicas.

---

## 3. `Reg_Natalí.ipynb`

### Análisis exploratorio y regresiones inferenciales

Este notebook contiene los análisis estadísticos finales del trabajo, integrando las métricas EEG calculadas previamente con variables clínicas, psicológicas y fisiológicas suministradas por la estudiante.

### Contenido principal del notebook

#### a) Preparación de datos
- Lectura de la base de datos consolidada.
- Eliminación de variables no relevantes.
- Manejo de valores faltantes.
- Conversión de variables categóricas y continuas.
- Creación de versiones continuas y categóricas de la eficiencia vagal.

#### b) Análisis exploratorio
- Boxplots y scatterplots para variables continuas.
- Crosstabs y visualizaciones para variables categóricas.
- Exploración visual de relaciones con:
  - Eficiencia vagal (VE)
  - FAA_F3
  - Perfil (variable categórica)

**Objetivo:**  
Identificar patrones preliminares y orientar la especificación de los modelos de regresión.

#### c) Modelos de regresión
- Regresión lineal (OLS) para eficiencia vagal y FAA.
- Regresión logística multinomial para Perfil.
- Evaluación de:
  - Significancia de coeficientes
  - Multicolinealidad (VIF)
  - Sobreajuste debido a bajo tamaño muestral

#### d) Selección de variables (Backward Selection)

Se implementan dos estrategias:
1. Eliminación basada únicamente en **p-values**.
2. Eliminación combinando **p-values y VIF**.

Cada iteración se guarda para permitir comparar:
- Variables retenidas
- R²
- AIC
- Multicolinealidad

**Objetivo:**  
Obtener modelos más parsimoniosos, estables e interpretables, adecuados para un contexto inferencial con tamaño muestral reducido.

---

## Consideraciones metodológicas

- El tamaño muestral es limitado (n = 22), por lo que los resultados deben interpretarse con cautela.
- Un R² elevado no implica relevancia individual de todas las variables.
- La selección de variables es clave para evitar sobreajuste y problemas de estimación.
- Los análisis exploratorios son fundamentales para contextualizar los resultados inferenciales.

---

## Nota final

Este repositorio está diseñado como **soporte metodológico y analítico** para la discusión del trabajo de grado. Los resultados no deben interpretarse como modelos predictivos finales, sino como herramientas para comprender relaciones entre variables **neurofisiológicas, psicológicas y clínicas**.

Ante cualquier duda o si se requieren análisis adicionales, el flujo puede ampliarse o ajustarse fácilmente.
