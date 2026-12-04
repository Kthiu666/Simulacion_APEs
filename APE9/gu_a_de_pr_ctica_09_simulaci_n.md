# Universidad Nacional de Loja (UNL)
**FEIRNNR - Carrera de Computación**

## Guía de Actividades Práctico-Experimentales Nro. 009

---

### 1. Datos Generales

| Campo | Detalle |
| :--- | :--- |
| **Asignatura** | Simulación |
| **Ciclo** | 5 |
| **Unidad** | U2: Generación de números pseudoaleatorios y generación de variables aleatorias |
| **Resultado de aprendizaje de la unidad** | R2. Interpreta los resultados de una Simulación, bajo los principios de solidaridad, transparencia, responsabilidad y honestidad. |
| **Práctica Nro.** | 09 |
| **Título de la Práctica** | Generación de variables aleatorias mediante el método de aceptación-rechazo de Von Neumann |
| **Nombre del Docente** | José O. Guamán Q. |
| **Fecha** | 26 de noviembre de 2026 / 27 de noviembre de 2026 |
| **Horario** | Jueves 10h30 a 11h30 / Viernes 07h30 a 09h30 |
| **Lugar** | Aula |
| **Tiempo planificado en el Sílabo** | 3 horas |

---

### 2. Objetivo(s) de la Práctica

Implementar y analizar el método de aceptación-rechazo de Von Neumann para generar variables aleatorias que sigan una distribución de probabilidad objetivo, utilizando distribuciones propuestas y herramientas computacionales en Python.

1. Comprender los fundamentos matemáticos del método de aceptación-rechazo y sus condiciones de aplicación.
2. Implementar el algoritmo de aceptación-rechazo mediante Python.
3. Generar muestras aleatorias a partir de una distribución objetivo utilizando una distribución propuesta.
4. Visualizar gráficamente los valores aceptados y rechazados.
5. Calcular e interpretar la eficiencia del algoritmo.
6. Analizar cómo influye la elección de la distribución propuesta en el rendimiento del método.

---

### 3. Materiales y Reactivos

* Computador.
* Lenguaje de programación Python.
* Lenguaje de programación Java.
* Entorno de desarrollo integrado (IDE).
* Generador de números pseudoaleatorios.

---

### 4. Equipos y Herramientas

* **Python 3.x.**
* **Jupyter Notebook o Google Colab.**
* **NumPy:** generación de números aleatorios y operaciones numéricas.
* **Matplotlib:** representación gráfica de resultados.
* **SciPy:** funciones estadísticas y distribuciones de probabilidad.

---

### 5. Procedimiento / Metodología

#### 5.1 Parte teórica

##### Fórmulas del método de aceptación-rechazo
1. **Distribución objetivo:**
   $$f(x) = 2x, \quad 0 \le x \le 1$$
2. **Distribución propuesta:**
   $$g(x) = 1, \quad 0 \le x \le 1$$
3. **Constante de aceptación:**
   $$M = \max\left(\frac{f(x)}{g(x)}\right) = 2$$
4. **Criterio de aceptación:**
   $$U \le X$$
   * Si se cumple: aceptar $X$.
   * Si no se cumple: rechazar $X$.
5. **Eficiencia del método:**
   $$E = \left(\frac{NA}{NG}\right) \times 100$$
   Donde:
   * $NA$: número de candidatos aceptados.
   * $NG$: número de candidatos generados.
   * **Eficiencia teórica:** 
     $$ET = \left(\frac{1}{M}\right) \times 100 = 50\%$$

##### Fórmulas para la actividad complementaria
Para la segunda distribución:
* **Distribución objetivo:** $f(x) = 3x^2, \quad 0 \le x \le 1$
* **Constante:** $M = 3$
* **Criterio:** $U \le X^2$
* **Eficiencia teórica:** $ET = 33.33\%$

#### 5.2 Implementación computacional

```text
ALGORITMO: ACEPTACION_RECHAZO
INICIO
  1. Definir el número de candidatos N.
  2. Definir la constante M = 2.
  3. Inicializar contador de aceptados = 0.
  4. Inicializar contador de rechazados = 0.
  5. REPETIR N VECES:
     5.1 Generar X aleatorio entre 0 y 1.
     5.2 Generar U aleatorio entre 0 y 1.
     5.3 Calcular f(X) = 2 * X.
     5.4 Calcular g(X) = 1.
     5.5 Calcular R = f(X) / (M * g(X)).
     5.6 SI U <= R ENTONCES:
           Guardar X.
           Incrementar aceptados.
         SI NO:
           Incrementar rechazados.
         FIN SI
  6. Calcular eficiencia: E = (aceptados / N) * 100.
  7. Mostrar resultados.
FIN
```

---

### 6. Resultados Esperados

Realizar tres simulaciones modificando el número de candidatos generados:
* $N = 1000$
* $N = 5000$
* $N = 10000$

Registrar las tasas de aceptación y comparar los resultados experimentales con la eficiencia teórica del $50\%$.

| Número de candidatos | Aceptados | Rechazados | Eficiencia |
| :---: | :---: | :---: | :---: |
| **1000** | | | |
| **5000** | | | |
| **10000** | | | |

*Nota: Se debe mostrar la gráfica de la curva y el histograma.*

---

### 7. Preguntas de Control

* ¿Cuál es el fundamento matemático del método de aceptación-rechazo de Von Neumann?
* ¿Por qué es necesario utilizar una constante $M$ para aplicar este método?
* ¿Qué representa la variable aleatoria uniforme $U$ en el algoritmo?
* ¿Por qué algunos candidatos generados son rechazados?
* ¿Qué relación existe entre la constante $M$ y la eficiencia del algoritmo?
* ¿Qué consecuencias tiene seleccionar una distribución propuesta muy diferente de la distribución objetivo?
* ¿Qué sucede con la precisión de los resultados cuando se incrementa el número de muestras?
* ¿En qué situaciones resulta conveniente utilizar aceptación-rechazo en lugar del método de la transformada inversa?

---

### 8. Evaluación

Práctica no calificada, pero necesaria para la siguiente práctica.

---

### 9. Bibliografía

* Diapositivas semana 9.

---

### 10. Elaboración y Aprobación

| Rol | Nombre | Cargo |
| :--- | :--- | :--- |
| **Elaborado por** | José Guamán | Docente |
| **Aprobado por** | Edison L. Coronel Romero | Director de Carrera |