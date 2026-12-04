# Práctica 10: Análisis y generación computacional de distribuciones de probabilidad

Simulación, ciclo 5 (Carrera de Computación, UNL). Docente: José O. Guamán Q.

Se generan 10 000 valores de cada una de nueve distribuciones (Uniforme, Beta, Erlang, Triangular,
Exponencial, Gamma, Poisson, Johnson SU y Normal) a partir de un generador congruencial lineal propio
con semilla fija 12345. Para cada una se calculan media, varianza y desviación estándar, se comparan con
los valores teóricos, se grafica el histograma con su densidad (o masa) teórica y se registra la tasa de
aceptación de las que usan aceptación-rechazo. También se estudia cómo baja el error al crecer la muestra.
El mismo experimento está en Java y en Python, y Python revisa que los dos den lo mismo.

## Cómo se ejecuta

Se necesita un JDK (probado con Java 17), Python 3.8 o posterior y Matplotlib:

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

Desde la raíz del proyecto, un solo comando compila y ejecuta Java y después Python:

```bash
./ejecutar.sh
```

Paso a paso (Java va primero porque Python lee sus archivos para comparar):

```bash
javac -encoding UTF-8 -d java/build $(find java/src -name "*.java")
java -cp java/build Main
python3 python/main.py
```

Java se ejecuta desde la raíz del proyecto, porque guarda sus archivos en `resultados/`. Al final Python
abre las 11 gráficas en pantalla; el programa termina al cerrarlas.

## Dónde están los parámetros

Todo lo que se puede cambiar está en un solo archivo por lenguaje:

- Python: `python/modelo/parametros.py`
- Java: `java/src/modelo/Parametros.java`

Ahí están `N`, `SEMILLA`, `INTERVALOS`, las constantes del generador (`LCG_A`, `LCG_C`, `LCG_M`) y los
parámetros de las nueve distribuciones con su justificación. El estudio del tamaño de la muestra
(`TAMANOS_CONVERGENCIA`, `REPETICIONES`) solo existe en Python. Si se cambia un valor hay que cambiarlo
en los dos lenguajes; si no, la comparación con Java dará "no".

Antes de empezar, el programa revisa los valores (`validar()`). Si alguno no sirve, dice cuál y termina.

## Estructura

```text
APE10/
├── README.md
├── .gitignore
├── requirements.txt
├── ejecutar.sh
├── python/
│   ├── main.py
│   ├── modelo/
│   │   ├── parametros.py       todos los valores configurables y su validación
│   │   ├── generador_lcg.py    generador congruencial lineal
│   │   ├── distribucion.py     las nueve distribuciones: generación, densidad y valores teóricos
│   │   ├── muestra.py          genera N valores y calcula sus medidas
│   │   ├── estadisticas.py     media, varianza y error relativo
│   │   ├── histograma.py       conteo por intervalos
│   │   ├── convergencia.py     efecto del tamaño de la muestra
│   │   └── comparador.py       lee los CSV de Java y compara
│   ├── vista/
│   │   ├── consola.py          tablas en la terminal
│   │   ├── archivo_csv.py      archivos CSV
│   │   └── graficas.py         gráficas
│   └── controlador/
│       └── controlador.py      los pasos de la guía, en orden
├── java/
│   └── src/
│       ├── Main.java
│       ├── modelo/             Parametros, GeneradorLCG, Funciones (Γ), Distribucion, Conteo,
│       │                       Muestra, Estadisticas, Histograma
│       ├── vista/              Consola, ArchivoCsv
│       └── controlador/        Controlador
├── resultados/
└── graficas/
```

El flujo en los dos lenguajes es `main → controlador → modelo → vista`.

## Cómo se genera cada distribución

U es un número uniforme entre 0 y 1 que sale del generador congruencial.

| Distribución | Parámetros | Método de generación |
|---|---|---|
| Uniforme | a = 2, b = 6 | directo: a + (b − a)·U |
| Beta | α = 2, β = 5 | aceptación-rechazo, candidato uniforme en (0, 1), M = f(moda) = 2,4576 |
| Erlang | k = 3, tasa = 0,5 | suma de k exponenciales (Transformada Inversa) |
| Triangular | a = 1, c = 3, b = 8 | aceptación-rechazo, candidato uniforme en (a, b), M = 2 |
| Exponencial | tasa = 0,2 | Transformada Inversa: −ln(1 − U)/tasa |
| Gamma | forma = 2,5, escala = 2 | aceptación-rechazo, candidato exponencial con media = forma, M = 1,6587 |
| Poisson | λ = 4 | Transformada Inversa discreta (búsqueda secuencial) |
| Johnson SU | γ = −1, δ = 2, ξ = 0, λ = 1 | X = ξ + λ·sinh((Z − γ)/δ), con Z normal estándar |
| Normal | μ = 50, σ = 10 | aceptación-rechazo para \|Z\| (candidato exponencial, M = √(2e/π)) y X = μ + σ·Z |

La guía menciona una eficiencia teórica del 50 %: es la de la Triangular (M = 2). Cada una de las otras
tiene su propio 1/M. El Johnson SU usa la misma normal que la Normal, por eso sus tasas son iguales.

## Archivos que se generan

| Archivo | Lo genera | Contenido |
|---|---|---|
| `resultados/medidas_java.csv`, `resultados/medidas_python.csv` | Java, Python | n, candidatos, aceptados, media, varianza y desviación de cada distribución |
| `resultados/histogramas_java.csv`, `resultados/histogramas_python.csv` | Java, Python | límites y frecuencia de cada intervalo de cada histograma |
| `resultados/convergencia_python.csv` | Python | error promedio de la media y de la varianza para N = 100, 500, 1000, 5000 y 10 000 (30 repeticiones), y el error esperado de la media |
| `graficas/distribucion_<nombre>.png` (9) | Python | histograma normalizado (frecuencia relativa en la Poisson), densidad o masa teórica y las medias teórica y experimental |
| `graficas/tasas_aceptacion.png` | Python | eficiencia experimental frente a la teórica 1/M, con la referencia del 50 % |
| `graficas/convergencia_tamano.png` | Python | error relativo frente al tamaño de la muestra, en escala logarítmica |

## Observaciones

- Cada distribución empieza con un generador nuevo y la misma semilla, así que los resultados se pueden
  repetir y Java y Python obtienen exactamente los mismos números.
- La varianza es la poblacional (se divide entre N).
- En el estudio de convergencia, la repetición r usa la semilla + r · 1 000 003. El error esperado de la
  media se calcula con 0,7979·σ/√N (0,7979 = √(2/π)), una aproximación válida para N grande.
- Java no tiene función gamma; `Funciones.gamma` la calcula con su integral sumando rectángulos.
