# Práctica 05 — Implementación y análisis del Generador Congruencial Lineal (LCG) en Python y Java

Asignatura: **Simulación** · Ciclo 5 · Unidad 2 (*Generación de números pseudoaleatorios y generación de variables aleatorias*) · Carrera de Computación — Universidad Nacional de Loja · Docente: Ing. José O. Guamán Q.

## Objetivos

Comprender el funcionamiento de un generador pseudoaleatorio mediante la implementación y evaluación del método congruencial lineal (LCG):

1. Implementar un generador LCG en **Python**.
2. Implementar exactamente el mismo algoritmo en **Java**.
3. Comparar las secuencias generadas, graficar su comportamiento, analizar el período y estudiar el efecto del cambio de semilla y de parámetros inadecuados.

## Fundamento teórico

El Generador Congruencial Lineal produce una sucesión determinista de enteros a partir de una semilla $X_0$ mediante la recurrencia:

$$X_{n+1} = (a \cdot X_n + c) \bmod m$$

y valores normalizados en el intervalo $[0, 1)$ mediante:

$$U_n = \frac{X_n}{m}$$

En esta práctica se emplean los parámetros solicitados en la guía:

- Multiplicador: `a = 1664525`
- Incremento: `c = 1013904223`
- Módulo: `m = 2^32 = 4294967296`
- Semilla principal: `X0 = 12345` (y semilla alternativa `X0 = 54321` para contraste)
- Tamaño de muestra: `N = 10 000` (se exporta desde $X_1$ hasta $X_{10000}$ tras actualizar $X_0$)

### Teorema de Hull–Dobell (período máximo)

Un LCG con $c \neq 0$ alcanza su período completo $P = m$ si y solo si se cumplen simultáneamente tres condiciones:

1. $\gcd(c, m) = 1$.
2. $a - 1$ es divisible por todo factor primo $p$ de $m$.
3. Si $4 \mid m$, entonces $4 \mid (a - 1)$.

Para asegurar equivalencia bit a bit entre Python (enteros de precisión arbitraria) y Java (enteros con signo de ancho fijo), la versión Java realiza la recurrencia en `long` de 64 bits: el máximo valor intermedio posible $a(m-1)+c \approx 7.15 \times 10^{15}$ cabe ampliamente en `Long.MAX_VALUE` ($\approx 9.22 \times 10^{18}$), y al ser $m = 2^{32} \le 2^{53}$, la división en coma flotante IEEE-754 de 64 bits (`double`/`float`) coincide exactamente en ambos lenguajes.

## Arquitectura del proyecto

El proyecto sigue una **arquitectura modular por capas** en ambos lenguajes (`domain`, `services`, `infrastructure`, `presentation`/`view` y `config`), evitando scripts monolíticos y aislando el núcleo matemático de la persistencia, la consola y las gráficas.

```text
APE5/
├── ape_guia simulacion semana 5.pdf          # Guía oficial de la práctica
├── .gitignore                                # Exclusiones locales (.venv/, java/build/, __pycache__/)
├── requirements.txt                          # Dependencias Python (matplotlib, numpy)
├── ejecutar.sh                               # Ejecutor rápido (Python + Java + gráficas)
├── README.md                                 # Esta documentación
├── python/
│   ├── main.py                               # Punto de entrada CLI
│   └── ape5/
│       ├── config.py                         # Parámetros de la guía, casos de período y rutas
│       ├── domain/
│       │   ├── parametros.py                 # Dataclass inmutable ParametrosLCG con validaciones
│       │   └── lcg.py                        # GeneradorLCG y modelo ObservacionLCG
│       ├── services/
│       │   ├── estadisticas.py               # Media, varianza, mín/máx, autocorrelación y Pearson
│       │   ├── periodo.py                    # Teorema de Hull-Dobell y detección empírica de ciclos
│       │   ├── comparador.py                 # Contraste Python vs Java y comparación de semillas
│       │   ├── puente_java.py                # Compilación y ejecución controlada de Java
│       │   └── orquestador.py                # Servicio de aplicación que coordina el flujo completo
│       ├── infrastructure/
│       │   └── repositorio_csv.py            # Lectura/escritura de CSV y resumen de texto
│       └── presentation/
│           ├── consola.py                    # Formato tabular de salida y conclusiones
│           └── graficas.py                   # Generación de las 4 figuras PNG con Matplotlib
├── java/
│   └── src/ape5/
│       ├── Main.java                         # Punto de entrada CLI en Java
│       ├── config/Configuracion.java         # Constantes y parseo de argumentos
│       ├── domain/
│       │   ├── ParametrosLCG.java            # Record inmutable con validación de rango y desbordamiento
│       │   ├── ObservacionLCG.java           # Record (indice, estado, uniforme)
│       │   └── GeneradorLCG.java             # Recurrencia LCG equivalente en aritmética long
│       ├── service/
│       │   ├── AnalisisEstadistico.java      # Estadísticas descriptivas en Java
│       │   ├── AnalisisHullDobell.java       # Verificación de las condiciones de Hull-Dobell
│       │   └── ServicioPractica05.java       # Orquestador del flujo en Java
│       ├── infrastructure/RepositorioCsv.java# Exportación exacta de secuencias CSV
│       └── view/ConsolaView.java             # Impresión tabular en consola
├── tests/
│   ├── test_lcg.py                           # Pruebas de recurrencia, rango, reinicio y validación
│   ├── test_periodo.py                       # Pruebas de Hull-Dobell y detección empírica de ciclos
│   └── test_equivalencia.py                  # Integración y equivalencia exacta Python vs Java
├── resultados/                               # Tablas CSV y resumen de ejecución
└── graficas/                                 # Figuras PNG de secuencia, distribución, semillas y período
```

### Flujo de dependencias

- **Python:** `main.py` → `ServicioPractica05` (`orquestador.py`) → `domain` + `services` (`estadisticas`, `periodo`, `comparador`, `puente_java`) → `infrastructure` (`repositorio_csv`) y `presentation` (`consola`, `graficas`).
- **Java:** `Main` → `ServicioPractica05` → `domain` (`ParametrosLCG`, `GeneradorLCG`) + `service` (`AnalisisEstadistico`, `AnalisisHullDobell`) → `infrastructure` (`RepositorioCsv`) y `view` (`ConsolaView`).

## Requisitos e instalación

- **Python 3.10 o superior** (verificado con Python 3.14.7).
- **JDK 17 o superior**, con `java` y `javac` disponibles en `PATH` (verificado con OpenJDK 27).
- `matplotlib` y `numpy` (solo para generar las gráficas PNG; la simulación, la comparación con Java y la suite `unittest` funcionan también con la biblioteca estándar de Python usando `--sin-graficas`).

Desde la carpeta `APE5/`:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

## Cómo ejecutar

### Ejecución completa (Python + Java + comparación + gráficas)

```bash
./ejecutar.sh
```

O directamente con Python:

```bash
python python/main.py
```

El programa genera las secuencias en Python, compila y ejecuta Java en `java/build/`, contrasta las 10 000 observaciones para ambas semillas, ejecuta el análisis de período, exporta los CSV en `resultados/` y crea las figuras en `graficas/`.

Opciones disponibles en `python/main.py`:

```bash
python python/main.py --help
python python/main.py --semilla 12345 --semilla-alternativa 54321 --cantidad 10000
python python/main.py --sin-graficas
python python/main.py --solo-python
```

### Ejecución independiente en Java

```bash
mkdir -p java/build
javac -encoding UTF-8 -d java/build $(find java/src -name "*.java")
java -Dfile.encoding=UTF-8 -cp java/build ape5.Main --salida resultados
```

## Resultados y comparaciones

### 1. Comparación de las primeras 20 observaciones (Python vs Java, semilla `12345`)

Al comparar las **10 000 observaciones** generadas independientemente por Python y Java con `a = 1664525`, `c = 1013904223`, `m = 2^32` y `X0 = 12345`, se obtiene **10 000 / 10 000 coincidencias exactas** tanto en el estado entero $X_n$ como en el valor normalizado $U_n$ (diferencia máxima `0.00e+00`).

| $n$ | $X_n$ (Python) | $X_n$ (Java) | $U_n$ (Python) | $U_n$ (Java) | $\|U_{\text{Py}} - U_{\text{Java}}\|$ | Coincide |
|---:|---:|---:|---:|---:|---:|:---:|
| 1 | 87628868 | 87628868 | 0.0204026857 | 0.0204026857 | 0.00e+00 | Sí |
| 2 | 71072467 | 71072467 | 0.0165478482 | 0.0165478482 | 0.00e+00 | Sí |
| 3 | 2332836374 | 2332836374 | 0.5431557945 | 0.5431557945 | 0.00e+00 | Sí |
| 4 | 2726892157 | 2726892157 | 0.6349040561 | 0.6349040561 | 0.00e+00 | Sí |
| 5 | 3908547000 | 3908547000 | 0.9100295138 | 0.9100295138 | 0.00e+00 | Sí |
| 6 | 483019191 | 483019191 | 0.1124616691 | 0.1124616691 | 0.00e+00 | Sí |
| 7 | 2129828778 | 2129828778 | 0.4958894053 | 0.4958894053 | 0.00e+00 | Sí |
| 8 | 2355140353 | 2355140353 | 0.5483488443 | 0.5483488443 | 0.00e+00 | Sí |
| 9 | 2560230508 | 2560230508 | 0.5961001171 | 0.5961001171 | 0.00e+00 | Sí |
| 10 | 3364893915 | 3364893915 | 0.7834504161 | 0.7834504161 | 0.00e+00 | Sí |
| 11 | 171172990 | 171172990 | 0.0398543174 | 0.0398543174 | 0.00e+00 | Sí |
| 12 | 3194601925 | 3194601925 | 0.7438012224 | 0.7438012224 | 0.00e+00 | Sí |
| 13 | 4148119648 | 4148119648 | 0.9658093676 | 0.9658093676 | 0.00e+00 | Sí |
| 14 | 316399679 | 316399679 | 0.0736675409 | 0.0736675409 | 0.00e+00 | Sí |
| 15 | 3004788882 | 3004788882 | 0.6996069294 | 0.6996069294 | 0.00e+00 | Sí |
| 16 | 1976948425 | 1976948425 | 0.4602941743 | 0.4602941743 | 0.00e+00 | Sí |
| 17 | 1702883732 | 1702883732 | 0.3964835154 | 0.3964835154 | 0.00e+00 | Sí |
| 18 | 4121112547 | 4121112547 | 0.9595212869 | 0.9595212869 | 0.00e+00 | Sí |
| 19 | 1744294886 | 1744294886 | 0.4061253010 | 0.4061253010 | 0.00e+00 | Sí |
| 20 | 4092090893 | 4092090893 | 0.9527641565 | 0.9527641565 | 0.00e+00 | Sí |

Con la semilla alternativa `X0 = 54321`, Python y Java también coinciden en los **10 000 / 10 000** valores con diferencia máxima `0.00e+00` (ver `resultados/comparacion_primeras_20_semilla_54321.csv`).

### 2. Comparación al cambiar la semilla (`12345` vs `54321`, $N = 10\,000$)

| Métrica | Referencia teórica $U(0, 1)$ | Semilla `12345` | Semilla `54321` |
|---|---:|---:|---:|
| Estados únicos observados | 10 000 | 10 000 | 10 000 |
| Media muestral | 0.50000000 | 0.49876985 | 0.49886970 |
| Error absoluto de la media | 0.00000000 | 0.00123015 | 0.00113030 |
| Varianza poblacional | 0.08333333 | 0.08301177 | 0.08358833 |
| Error absoluto de la varianza | 0.00000000 | 0.00032157 | 0.00025499 |
| Desviación estándar | 0.28867513 | 0.28811763 | 0.28911646 |
| Mínimo $U_n$ | $\to 0$ | 0.00005908 | 0.00007839 |
| Máximo $U_n$ | $\to 1$ | 0.99992597 | 0.99984618 |
| Autocorrelación lag-1 | 0.00000000 | -0.01531101 | -0.00196763 |

- **Coincidencias en la misma posición:** `0 / 10 000`.
- **Correlación de Pearson entre ambas secuencias:** `+0.01439154` (próxima a 0).
- **Interpretación:** cambiar la semilla genera una trayectoria distinta desde el primer término ($X_1 = 87628868$ frente a $X_1 = 1238253532$), pero preserva las propiedades estadísticas globales de una uniforme $U(0, 1)$.

### 3. Análisis del período (Hull–Dobell y contraste empírico)

Para el generador principal ($a = 1664525$, $c = 1013904223$, $m = 2^{32}$):

1. $\gcd(1013904223, 2^{32}) = 1$ (ya que $c$ es impar y el único factor primo de $m$ es $2$).
2. $a - 1 = 1664524$ es divisible por $2$.
3. Como $4 \mid 2^{32}$, se verifica $1664524 \div 4 = 416131$ exacto ($4 \mid (a - 1)$).

Por el teorema de Hull–Dobell, su período garantizado es **completo**: $P = 2^{32} = 4\,294\,967\,296$. En los 10 000 valores generados no existe ninguna repetición (10 000 estados únicos).

Para demostrar empíricamente qué ocurre al incumplir estas condiciones, se incluyeron cuatro escenarios de contraste con módulo pequeño ($m = 64$):

| Caso | $a$ | $c$ | $m$ | $X_0$ | Hull–Dobell | Período empírico | Pre-período | Observación |
|---|---:|---:|---:|---:|:---:|---:|---:|---|
| `lcg_principal` | 1664525 | 1013904223 | $2^{32}$ | 12345 | Cumple | $>10\,000$ ($2^{32}$) | — | Sin repeticiones en la muestra; período completo |
| `completo_modulo_pequeno` | 5 | 3 | 64 | 1 | Cumple | 64 | 0 | Recorre exactamente los 64 estados posibles |
| `sin_incremento_c_cero` | 5 | 0 | 64 | 1 | No cumple | 16 | 0 | Con $c = 0$ y $m = 2^6$, el período máximo cae a $m/4 = 16$ |
| `violacion_mcd_y_multiplo4` | 2 | 4 | 64 | 1 | No cumple | 1 | 6 | Tras 6 pasos colapsa al punto fijo `60` |
| `colapso_a_cero` | 4 | 0 | 64 | 3 | No cumple | 1 | 3 | Tras 3 pasos degenera permanentemente en `0` |

### 4. Gráficas generadas

Todas las figuras se guardan en `graficas/`:

- `graficas/secuencia_lcg_12345.png`: serie de los primeros 200 valores normalizados y dispersión completa de los 10 000 valores alrededor de la media teórica `0.5`.
- `graficas/distribucion_y_pares_12345.png`: histograma normalizado en 20 clases frente a la densidad teórica $f(u) = 1$, junto al diagrama de dispersión de pares consecutivos $(U_n, U_{n+1})$.
- `graficas/comparacion_semillas.png`: divergencia término a término entre las semillas `12345` y `54321` (primeros 60 valores) e histogramas comparativos.
- `graficas/analisis_periodo_parametros.png`: comparación visual de los cuatro escenarios con $m = 64$, mostrando el contraste entre período completo, ciclo reducido y colapso a puntos fijos.

## Archivos de salida

| Archivo | Contenido |
|---|---|
| `resultados/secuencia_python_semilla_12345.csv` | 10 000 observaciones $(n, X_n, U_n)$ generadas en Python (semilla `12345`) |
| `resultados/secuencia_java_semilla_12345.csv` | 10 000 observaciones $(n, X_n, U_n)$ generadas en Java (semilla `12345`) |
| `resultados/comparacion_primeras_20_semilla_12345.csv` | Tabla comparativa de las primeras 20 observaciones (semilla `12345`) |
| `resultados/secuencia_python_semilla_54321.csv` | 10 000 observaciones en Python (semilla alternativa `54321`) |
| `resultados/secuencia_java_semilla_54321.csv` | 10 000 observaciones en Java (semilla alternativa `54321`) |
| `resultados/comparacion_primeras_20_semilla_54321.csv` | Tabla comparativa de las primeras 20 observaciones (semilla `54321`) |
| `resultados/comparacion_semillas.csv` | Métricas descriptivas de ambas semillas |
| `resultados/analisis_periodo.csv` | Verificación de Hull–Dobell y detección empírica de ciclos |
| `resultados/resumen_ejecucion.txt` | Reporte consolidado de la corrida |

## Conclusiones

1. **Equivalencia entre lenguajes:** Python y Java produjeron exactamente los mismos 10 000 estados enteros y los mismos valores normalizados $U_n$ (diferencia máxima `0.00e+00`) tanto para la semilla `12345` como para `54321`, confirmando que el algoritmo es completamente portable cuando se evita el desbordamiento de enteros en Java mediante `long`.
2. **Calidad estadística inicial y período:** los parámetros de la guía satisfacen el teorema de Hull–Dobell y aseguran un período completo de $2^{32}$, sin repeticiones en la muestra; la media (`0.4988`), la varianza (`0.0830`) y la dispersión de pares consecutivos son consistentes con una distribución $U(0, 1)$.
3. **Rol determinante de la semilla:** modificar $X_0$ cambia completamente la secuencia desde el primer valor (0 coincidencias posicionales y correlación $+0.0144$), pero mantiene estables las propiedades estadísticas globales; fijar la misma semilla garantiza reproducibilidad exacta.
4. **Sensibilidad a parámetros inadecuados:** violar las condiciones de Hull–Dobell reduce drásticamente el período (como $P = 16$ con $c = 0$) o hace que el generador colapse a un único valor constante (como $X_n = 60$ o $X_n = 0$), invalidando cualquier simulación basada en él.

## Preguntas de control

1. **¿Qué significa pseudoaleatorio?**  
   Significa que los números son generados por un algoritmo matemático completamente determinista, pero exhiben propiedades estadísticas similares a las de una secuencia verdaderamente aleatoria (uniformidad en $[0, 1)$ y baja correlación aparente). Si se conocen la fórmula, los parámetros y la semilla, la secuencia es totalmente predecible y reproducible.

2. **¿Qué función cumple la semilla?**  
   La semilla ($X_0$) fija el estado inicial de la recurrencia. Determina el punto de partida dentro del ciclo del generador: una misma semilla reproduce exactamente la misma secuencia (esencial para depurar, auditar y comparar experimentos), mientras que semillas distintas producen trayectorias diferentes para ejecutar réplicas independientes de una simulación.

3. **¿Qué significa período?**  
   El período ($P$) es la cantidad de valores que genera el algoritmo antes de repetir un estado previo y entrar nuevamente en el mismo ciclo. Como un LCG tiene a lo sumo $m$ estados posibles $\{0, 1, \dots, m-1\}$, su período nunca puede superar $m$. Un período largo es indispensable para que una simulación no reutilice la misma secuencia de números.

4. **¿Qué ocurre si se utilizan parámetros inadecuados?**  
   El generador pierde calidad estadística: su período se acorta drásticamente (repitiendo pocos valores una y otra vez), puede presentar fuertes correlaciones entre términos consecutivos (patrones en hiperplanos o líneas), sesgar frecuencias o incluso colapsar hacia un punto fijo tras unos pocos pasos, como se comprobó en los casos de contraste con $m = 64$.

5. **¿Qué ventaja tiene implementar el mismo algoritmo en dos lenguajes?**  
   Permite realizar **verificación cruzada independiente**: si dos implementaciones distintas producen exactamente los mismos resultados, se confirma que el modelo matemático se codificó sin errores de lógica, precedencia ni desbordamiento numérico. Además, facilita evaluar portabilidad, precisión en coma flotante y reproducibilidad entre plataformas (por ejemplo, combinar análisis y visualización en Python con motores de alto rendimiento en Java).

## Pruebas automatizadas

La suite de pruebas (`tests/`) verifica el cálculo manual de estados, el rango $[0, 1)$, la reproducibilidad, el rechazo de parámetros inválidos, las condiciones de Hull–Dobell, la detección empírica de ciclos y la equivalencia exacta de los 10 000 valores entre Python y Java para ambas semillas.

Desde `APE5/`:

```bash
python3 -m unittest discover -s tests -v
```

Estado comprobado: **12 pruebas aprobadas** (`test_lcg.py`, `test_periodo.py` y `test_equivalencia.py`).
