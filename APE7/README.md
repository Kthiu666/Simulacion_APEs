# APE 7: estimación de π con Monte Carlo

Proyecto por consola para la práctica 007 de Simulación. Incluye implementaciones
equivalentes en **Python y Java**, resultados ejecutados, cuadro comparativo,
gráficas estáticas y verificaciones automatizadas.

**Nota sobre la rúbrica:** la fila de implementación menciona M/M/1; el título,
la teoría, el procedimiento y los resultados esperados solicitan estimar π. Se
desarrolla ese experimento y se deja constancia de la inconsistencia para
revisión docente.

## Modelo utilizado

**Monte Carlo geométrico por aceptación y rechazo.** Se generan N puntos
uniformes en el cuadrado `[-1, 1) × [-1, 1)` y se cuentan los que cumplen
`x*x + y*y <= 1`. Como la razón de áreas es π/4:

```text
pi_estimado = 4 * puntos_dentro / N
error_absoluto = abs(pi_estimado - pi_referencia)
```

Se usan 1 000, 10 000, 100 000 y 1 000 000 de puntos. Ambos programas comparten
el LCG `s = (1664525*s + 1013904223) mod 2^32`, la semilla 2026 y el orden de
operaciones. Cada coordenada consume un estado nuevo. Esto permite reproducir
la secuencia entre lenguajes.

## Requisitos

- Python 3.10 o posterior para las simulaciones, el ejecutor y las pruebas.
- JDK 17 o posterior, con `java` y `javac` en PATH.
- Los programas usan únicamente la biblioteca estándar: no requieren NumPy,
  Pandas, interfaz gráfica ni acceso a internet durante la ejecución.
- `requirements.txt` y `requirements-lock.txt` documentan el entorno usado
  originalmente para la generación de figuras e informes; no hacen falta para
  ejecutar la simulación ni las verificaciones.

El entorno realmente utilizado consta en
[resultados/entorno.json](resultados/entorno.json).

## Ejecución completa de la simulación

Desde esta carpeta:

```bash
python3 scripts/ejecutar.py
```

El comando compila Java en `build/`, ejecuta los dos programas de forma
secuencial, guarda los CSV en `resultados/`, verifica las coincidencias y
ejecuta las pruebas. **Reemplaza los resultados de una ejecución anterior**.

También admite cambiar semilla y número de repeticiones:

```bash
python3 scripts/ejecutar.py --semilla 2026 --repeticiones 7
```

La misma semilla reproduce los valores numéricos. Los tiempos dependen del
equipo y de su carga.

## Ejecución independiente

```bash
python3 python/main.py
javac -encoding UTF-8 -d build java/*.java
java -cp build Main
```

Ambos programas aceptan las mismas opciones:

```bash
python3 python/main.py --semilla 2026 --muestras 1000 10000 100000 1000000 --repeticiones 7 --salida tmp/prueba
java -cp build Main --semilla 2026 --muestras 1000 10000 100000 1000000 --repeticiones 7 --salida tmp/prueba
```

`--semilla` debe estar entre 0 y 4294967295. Muestras y repeticiones deben ser
positivas; las muestras no se pueden duplicar. Consultar opciones con `--help`.

## Resultados y evidencias

- [Cuadro comparativo con valores completos](resultados/comparacion.csv): π de
  cada lenguaje, error, tiempos y razón Python/Java.
- [Salidas por tamaño](resultados/python.csv) y [de Java](resultados/java.csv),
  con las [secuencias exportadas](resultados/secuencia_python.csv) y los
  [tiempos individuales](resultados/tiempos_python.csv).
- [Registro real de ejecución](resultados/ejecucion.txt) y
  [verificación](resultados/verificacion.txt).
- [Gráficas estáticas](docs/figuras/): modelo, error y tiempos. No forman una
  interfaz para la simulación.

Los resultados de ambos lenguajes coinciden; no se inventan diferencias
numéricas para llenar la comparación. Como la semilla y el algoritmo son
comunes, las diferencias se limitan a los tiempos medidos.

## Cómo se comparan los tiempos

Se realizan cinco calentamientos globales de 100 000 puntos y dos por cada
tamaño en ambos lenguajes. Después se registran siete tiempos individuales y su
**mediana**, mínimo y máximo. Solo se mide la función que genera y cuenta
puntos, con relojes de duración de alta resolución. No se incluyen
compilación, arranque de procesos, archivos ni gráficas.

Se utiliza el mismo algoritmo con bucles explícitos; Python no está vectorizado
con NumPy. Esta comparación describe estas implementaciones en este entorno. El
calentamiento reduce efectos iniciales de la JVM/JIT, pero no elimina todo el
ruido. Las referencias de los relojes son
[Python `perf_counter_ns`](https://docs.python.org/3/library/time.html#time.perf_counter_ns)
y [Java `nanoTime`](https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/lang/System.html#nanoTime()).

Cada N y cada repetición reinician la misma semilla: los tamaños son prefijos de
la misma secuencia y las repeticiones sirven para medir tiempos. No se
consideran réplicas estadísticas independientes. La escala ideal del error es
`O(1/raíz(N))`, bajo uniformidad e independencia; el error de una ejecución
puede aumentar. El LCG tiene correlaciones y no es criptográfico.

## Verificación

```bash
python3 tests/verificar.py
```

Las cuatro pruebas comprueban un vector de referencia del LCG, un caso
geométrico conocido, los cuatro conteos originales con semilla 2026, rechazo de
entradas inválidas y equivalencia Python/Java con semillas 0, 2026 y
4294967295. El ejecutor también contrasta los 20 estados exportados y los
conteos, π y errores de los cuatro experimentos principales.

## Estructura

```text
APE7/
├── python/
│   ├── generador.py            # Estado del LCG y uniformes
│   ├── simulacion.py           # Generación y conteo de puntos
│   ├── experimento.py          # Tiempos, estimación, error y CSV
│   └── main.py                 # Opciones de consola y ejecución
├── java/
│   ├── GeneradorLCG.java       # Generador equivalente al de Python
│   ├── SimulacionMonteCarlo.java # Modelo geométrico
│   ├── Experimento.java        # Calentamiento, medición y CSV
│   └── Main.java               # Opciones de consola y ejecución
├── scripts/ejecutar.py          # Compilación, ejecución, comparación y pruebas
├── tests/verificar.py           # Verificación del modelo y equivalencia
├── resultados/                  # CSV, secuencias, tiempos y registros
├── docs/figuras/                # Gráficas estáticas del modelo, error y tiempos
├── requirements.txt             # Entorno de documentación
├── requirements-lock.txt        # Versiones instaladas
└── README.md
```

Cada archivo tiene una responsabilidad. `main.py` y `Main.java` son los puntos
de entrada; el generador conserva y actualiza el estado pseudoaleatorio; la
simulación cuenta puntos; el experimento mide el cálculo, obtiene π y su error
y exporta los datos. El flujo de dependencias es
`main → experimento → simulacion → generador`.

## Declaración de IA y pendientes personales

Se recibió asistencia **sustancial** de Codex para el modelo, código, pruebas,
ejecución y documentación.
