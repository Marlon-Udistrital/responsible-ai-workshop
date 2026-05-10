# RESPONSIBLE AI WORKSHOP
# Taller: Auditoría Ética de un Modelo de Inteligencia Artificial

Autor: Marlon Herrera

============================================================
1. DESCRIPCIÓN GENERAL DEL TALLER
============================================================

En este taller se analizará un sistema de inteligencia artificial
utilizado por una entidad bancaria para aprobar o rechazar solicitudes
de crédito.

El objetivo es identificar si el modelo presenta sesgos relacionados
con el género de las personas y comprender por qué toma determinadas
decisiones.

Este ejercicio permite aplicar conceptos de:

- Ethical & Responsible AI Engineering
- Fairness (Equidad)
- Explainability (Explicabilidad)
- Machine Learning
- Auditoría de modelos

============================================================
2. CONTEXTO DEL PROBLEMA
============================================================

Un banco implementó un modelo de inteligencia artificial para evaluar
solicitudes de crédito.

El modelo utiliza las siguientes variables:

- Género
- Ingreso mensual
- Edad
- Puntaje crediticio

El sistema genera una predicción:

- 1 = Crédito aprobado
- 0 = Crédito rechazado

La preocupación del banco es determinar si el modelo discrimina
a algún grupo de personas.

============================================================
3. OBJETIVOS DEL TALLER
============================================================

Al finalizar el taller, el estudiante será capaz de:

1. Cargar y analizar un conjunto de datos.
2. Entrenar un modelo de Machine Learning.
3. Evaluar el desempeño del modelo.
4. Detectar posibles sesgos por género.
5. Interpretar los resultados.
6. Proponer acciones de mitigación.

============================================================
4. ESTRUCTURA DEL PROYECTO
============================================================

responsible-ai-workshop/
│
├── README.txt
├── requirements.txt
│
├── data/
│   └── credit_data.csv
│
├── src/
│   └── train_model.py
│
└── notebooks/
    └── responsible_ai_workshop.ipynb

============================================================
5. DESCRIPCIÓN DE ARCHIVOS
============================================================

README.txt
    Documento con instrucciones detalladas del taller.

requirements.txt
    Lista de librerías necesarias para ejecutar el proyecto.

data/credit_data.csv
    Dataset con información de clientes y resultados de crédito.

src/train_model.py
    Script principal para entrenar y evaluar el modelo.

notebooks/responsible_ai_workshop.ipynb
    Notebook para análisis interactivo y explicaciones.

============================================================
6. REQUISITOS PREVIOS
============================================================

Software requerido:

- Python 3.10 o superior
- pip
- Jupyter Notebook (opcional)

Conocimientos recomendados:

- Python básico
- Machine Learning básico
- Ética en Inteligencia Artificial

============================================================
7. INSTALACIÓN
============================================================

Paso 1: Descargar o clonar el proyecto.

Paso 2: Abrir una terminal en la carpeta del proyecto.

Paso 3: Instalar las dependencias.

Comando:

pip install -r requirements.txt

============================================================
8. LIBRERÍAS UTILIZADAS
============================================================

- pandas
- numpy
- scikit-learn
- shap
- matplotlib
- jupyter

============================================================
9. EJECUCIÓN DEL TALLER
============================================================

Ejecutar el siguiente comando:

python src/train_model.py

El programa mostrará:

1. Accuracy del modelo.
2. Tasa de aprobación por género.

============================================================
10. VARIABLES DEL DATASET
============================================================

gender
    Género del solicitante (Male / Female)

income
    Ingreso mensual

age
    Edad del solicitante

credit_score
    Puntaje crediticio

approved
    1 = Aprobado
    0 = Rechazado

============================================================
11. METODOLOGÍA DEL TALLER
============================================================

FASE 1. Exploración de datos
- Revisar el archivo CSV.
- Identificar variables.

FASE 2. Entrenamiento del modelo
- Ejecutar train_model.py.

FASE 3. Evaluación
- Analizar el accuracy.

FASE 4. Auditoría ética
- Comparar la tasa de aprobación entre hombres y mujeres.

FASE 5. Interpretación
- Determinar si existe sesgo.

FASE 6. Mitigación
- Proponer acciones correctivas.

============================================================
12. ACTIVIDADES A REALIZAR
============================================================

Actividad 1:
Abrir el archivo credit_data.csv y revisar su contenido.

Actividad 2:
Ejecutar el script train_model.py.

Actividad 3:
Registrar el accuracy obtenido.

Actividad 4:
Analizar la tasa de aprobación por género.

Actividad 5:
Responder las preguntas finales.

============================================================
13. RESULTADOS ESPERADOS
============================================================

Los estudiantes deben identificar:

- Si el modelo favorece a un género.
- Qué tan preciso es el modelo.
- Qué acciones podrían reducir el sesgo.

============================================================
14. PREGUNTAS DEL TALLER
============================================================

1. ¿Cuál fue el accuracy del modelo?
2. ¿Qué género obtuvo mayor tasa de aprobación?
3. ¿Existe evidencia de sesgo?
4. ¿Es ético utilizar este modelo?
5. ¿Qué mejoras propondrías?

============================================================
15. PROPUESTAS DE MITIGACIÓN
============================================================

- Balancear el conjunto de datos.
- Eliminar variables sensibles.
- Aplicar métricas de fairness.
- Realizar auditorías periódicas.
- Implementar supervisión humana.

============================================================
16. RELACIÓN CON ETHICAL & RESPONSIBLE AI ENGINEERING
============================================================

Este taller aplica los principios de:

- Fairness
- Transparency
- Accountability
- Human Oversight
- Governance

============================================================
17. CRITERIOS DE EVALUACIÓN
============================================================

Se evaluará:

- Correcta ejecución del código.
- Interpretación de resultados.
- Identificación de sesgos.
- Calidad de las respuestas.
- Propuestas de mejora.

============================================================
18. CONCLUSIÓN
============================================================

La inteligencia artificial puede generar decisiones injustas si
no es auditada correctamente.

Responsible AI Engineering busca garantizar que los modelos sean:

- Justos
- Transparentes
- Seguros
- Confiables
- Supervisados por humanos

============================================================
19. REFERENCIAS
============================================================

- NIST AI Risk Management Framework
- EU AI Act
- IBM AI Fairness 360
- SHAP Documentation
- Scikit-learn Documentation

============================================================
20. AUTOR
============================================================

Marlon Herrera
Ethical & Responsible AI Engineering Workshop

