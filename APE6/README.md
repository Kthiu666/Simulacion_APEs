# Validación de generadores LCG en Python y Java

Implementaciones de un generador congruencial lineal, Chi-cuadrado y Kolmogorov-Smirnov. Ejecuta las mismas configuraciones en ambos lenguajes, compara cada estado y valor generado, exporta los cálculos y dibuja sus distribuciones. Incluye un experimento complementario de Monte Carlo para estimar π.

## Requisitos y ejecución

Python 3.12 o superior y **JDK 17 o superior**. Deben estar disponibles `java` y `javac` en el PATH. Java no necesita Maven ni bibliotecas externas.

Desde esta carpeta, en Linux o macOS:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r python/requirements.txt
python python/ejecutar.py
```

En Windows, usar `py -m venv .venv` y activar con `.venv\Scripts\Activate.ps1` en PowerShell; los demás comandos son iguales. Si el entorno virtual ya existe, solo se activa. También se puede ejecutar directamente `.venv/bin/python python/ejecutar.py` en Linux.

El comando compila las clases Java, ejecuta ambos lenguajes y escribe en `resultados/`. No abre ventanas. La consola muestra una síntesis; las secuencias completas se guardan en CSV. Una ejecución completa con las configuraciones incluidas suele requerir unos segundos, según el equipo.

```bash
python python/ejecutar.py --help
python python/ejecutar.py --sin-pi --salida resultados_solo_uniformidad
python python/ejecutar.py --config configuraciones.json --salida resultados_nuevos
python -m unittest discover -s python/tests -t python -v
```

Use una salida diferente para conservar una ejecución anterior: los archivos de igual nombre se reemplazan. No ejecute simultáneamente dos procesos que compartan la misma salida. `--sin-pi` evita el complemento y sus tiempos; conviene utilizar una salida nueva para no confundir archivos de corridas previas.

## Organización y patrones

```text
configuraciones.json             Diseño común para ambos lenguajes
python/
  ejecutar.py                    Punto de entrada y coordinación de ambos lenguajes
  requirements.txt               Dependencias de Python
  ape6/
    cli.py                       Opciones y errores de consola
    modelos.py                   Parámetros inmutables y restricciones
    generadores.py               LCG y fábrica de generadores
    pruebas.py                   Contrato y estrategias Chi-cuadrado y KS
    montecarlo.py                 Conteo geométrico y medición en Python
    experimento.py               Coordinación y comparación con Java
    persistencia.py              Adaptador de exportación CSV y JSON
    graficos.py                  Figuras PNG con Matplotlib
  tests/
    test_practica.py             Verificación matemática con unittest
java/
  src/ape6/
    ParametrosLCG.java            Record de parámetros validados
    GeneradorLCG.java             Recurrencia LCG
    PruebaUniformidad.java        Contrato Strategy
    ChiCuadrado.java              Frecuencias y suma de contribuciones
    KolmogorovSmirnov.java        Ordenación y diferencias de las CDF
    Distribuciones.java          Colas Chi-cuadrado y KS
    ResultadoPrueba.java         Resultado inmutable y decisión
    MonteCarlo.java              Conteo de puntos
    Main.java                    Consola, exportación y medición
  test/ape6/Verificacion.java     Vectores conocidos y malla numérica
```

`python/` contiene el código, las pruebas y las dependencias específicas de Python; `java/` contiene las fuentes y las pruebas de Java. `python/ejecutar.py` inicia la aplicación escrita en Python, que también compila y compara Java. La configuración y los resultados son compartidos por ambos lenguajes y permanecen en la raíz. `.venv/` es el entorno local de ejecución, excluido del control de versiones.

También se puede ejecutar desde `python/` con `python ejecutar.py`: las rutas predeterminadas a la configuración, Java y los resultados se resuelven desde la ubicación del proyecto. Si se especifica una ruta relativa con `--config` o `--salida`, se interpreta desde la carpeta actual.

- **Strategy:** cada prueba implementa `PruebaUniformidad`. El coordinador aplica ambas sin mezclar sus fórmulas. Permite añadir otra prueba con el mismo contrato.
- **Simple Factory:** `FabricaGeneradores.crear` entrega un LCG nuevo por corrida. Evita que una prueba o repetición herede el estado de otra. Es una fábrica sencilla, sin una jerarquía artificial de generadores.
- **Adaptador de persistencia:** `RepositorioResultados` concentra CSV y JSON. Los cálculos no dependen de dónde se escriban los archivos.
- **Servicio de aplicación:** `experimento.py` coordina generación, estrategias, Java, comparación y figuras. Las clases de dominio no lanzan procesos ni construyen gráficos.

Se separan responsabilidades porque la recurrencia, las pruebas y los archivos cambian por razones distintas. Se usan objetos de datos inmutables para que los parámetros no cambien accidentalmente durante una corrida.

## Correspondencia con los algoritmos

### Generación

```text
estado = semilla
repetir n veces:
    estado = (a * estado + c) mod m
    u = estado / m
    guardar estado y u
```

Se guarda **X1 como primera salida**, después de actualizar la semilla X0. Como `0 <= estado < m`, la normalización produce `[0,1)`: cero es posible y uno no. No se usa `random` ni `numpy.random`.

### Chi-cuadrado

El intervalo se divide en k clases `[i/k,(i+1)/k)`. Cada valor incrementa una frecuencia; se calcula `E=n/k` y se suman los términos `(O-E)^2/E`. Los grados de libertad son `k-1` porque U(0,1) está completamente especificada y no se estiman parámetros.

Python usa `scipy.stats.chi2.sf` **solo para convertir el estadístico en valor p**. Java evalúa la gamma incompleta regularizada mediante serie o fracción continua. No se delega el conteo ni la suma del pseudocódigo a una prueba prefabricada.

### Kolmogorov-Smirnov

Para los valores ordenados, con índices `i=1,...,n`:

```text
D+ = max(i/n - u[i])
D- = max(u[i] - (i-1)/n)
D  = max(D+, D-)
```

Se necesitan ambos lados del salto de la función empírica. La referencia uniforme tiene `F(u)=u`. Ambos lenguajes calculan el p bilateral **asintótico**, con `z=sqrt(n)*D`; Python usa `kstwobign.sf(z)` y Java dos series equivalentes de la distribución límite de Kolmogorov. La aproximación se declara para no confundirla con el método de muestra finita. Es apropiada como aproximación del ejercicio con n=10 000; para muestras pequeñas puede diferir del p de `kstest(method="exact")`.

En ambas pruebas se aplica `p < alpha`: rechazar H0; `p >= alpha`: no rechazar H0. El valor p no es la probabilidad de que H0 sea verdadera.

## Configuración reproducible

`configuraciones.json` fija n=10 000, k=10, alpha=0.05 y tres casos elegidos para contrastar comportamientos. La consigna de la práctica no fija los parámetros LCG; son decisiones del experimento.

| Nombre | Semilla | a | c | m | Propósito |
| --- | ---: | ---: | ---: | ---: | --- |
| referencia | 42 | 1664525 | 1013904223 | 4294967296 | Caso de referencia con módulo amplio |
| ciclo_corto | 0 | 1 | 1 | 100 | Uniformidad de frecuencias con dependencia evidente |
| colapsado | 3 | 4 | 0 | 256 | Control que converge al estado cero |

Se puede copiar el JSON, cambiar parámetros y pasarlo con `--config`. Los nombres deben ser únicos y usar minúsculas, números, `_` o `-`. Se exige `n/k >= 5`. Para asegurar el mismo resultado aritmético en Java, `a*(m-1)+c` debe caber en un `long` positivo; además `m <= 2^53` mantiene exacta la conversión de los enteros a `double`. Cada lenguaje reinicia su semilla en cada corrida.

No se cambia la semilla hasta conseguir un p alto: los casos se fijan antes de observar las pruebas. Un p mayor no establece un ranking de calidad del generador.

## Archivos de salida

| Archivo o patrón dentro de `resultados/` | Contenido |
| --- | --- |
| `configuracion_ejecutada.json` | Parámetros efectivos de la corrida |
| `entorno.json` | Fecha UTC, versiones, plataforma y hashes del código |
| `ejecucion.txt` | Resumen de la consola |
| `resumen_pruebas.csv` y `.json` | Estadísticos y p de ambos lenguajes, decisiones y estados distintos |
| `comparacion_pi.csv` | π, error absoluto y medianas de tiempo por caso y N |
| `comparacion_distribuciones.png`, `comparacion_pares.png` | Figuras que reúnen las configuraciones con sus nombres |
| `<caso>/secuencia_python.csv`, `secuencia_java.csv` | Los n estados enteros y sus valores normalizados |
| `<caso>/comparacion_secuencias.csv` | Comparación fila por fila de todos los datos |
| `<caso>/frecuencias_python.csv` | Límites, O, E y aporte a Chi-cuadrado por clase |
| `<caso>/frecuencias_java.csv` | Frecuencias calculadas independientemente en Java |
| `<caso>/detalle_ks.csv` | Todos los valores ordenados y las dos diferencias |
| `<caso>/pruebas_python.json`, `pruebas_java.csv` | Resultados por lenguaje |
| `<caso>/*_diagnostico.png` | Frecuencias, CDF y pares consecutivos |
| `<caso>/*_desviacion.png` | Detalle de Fₙ(u)−u |
| `<caso>/pi_python.json`, `pi_java.csv` | Conteos, estimaciones y mediciones |
| `<caso>/tiempos_python.csv`, `tiempos_java.csv` | Tiempos individuales de cada repetición |

La comparación exige igualdad exacta de todos los estados enteros y de los valores `double` leídos de Java. Se verifican también frecuencias y decisiones; se admite tolerancia de `1e-12` absoluta y `1e-10` relativa para estadísticos y p, por redondeo de las funciones numéricas. Los CSV pueden mostrar distinta cantidad de decimales aunque representen el mismo número. Para inspeccionar los estados, no redondearlos al importarlos en otra herramienta.

## Interpretar los gráficos y las pruebas

Las barras deberían fluctuar alrededor de `E=1000`. Las CDF deberían quedar cerca de la diagonal. El gráfico de desviación amplía diferencias pequeñas; en el gráfico de pares se buscan líneas, repeticiones o concentraciones evidentes. No observar patrones en un dibujo no demuestra independencia.

El caso `ciclo_corto` recorre exactamente los 100 estados del módulo y repite el ciclo 100 veces. Cada clase recibe 1000 datos: Chi-cuadrado vale cero. KS tampoco rechaza para esta n, pero el gráfico de pares forma una estructura casi diagonal. Los p habituales suponen una muestra independiente y una referencia continua: frente a un LCG discreto y dependiente, especialmente con módulo pequeño, son diagnósticos nominales, no una certificación estadística de aleatoriedad. El caso `colapsado` concentra casi todo en cero y ambas pruebas lo detectan.

Los p extremadamente pequeños pueden aparecer como `0` por subdesbordamiento de coma flotante; significa que son numéricamente despreciables, no que la probabilidad matemática sea exactamente cero.

## Experimento de π y tiempos

Cada punto usa dos salidas consecutivas `(x,y)` del LCG. Se cuenta `x²+y² <= 1` dentro del cuadrado unidad; el área del cuarto de círculo es `π/4`, de modo que `π_estimado=4*dentro/N`. Aquí N cuenta **puntos** y requiere **2N números**, mientras que n=10 000 es la muestra unidimensional de las pruebas.

Se ensayan N=1000, 10000, 100000 y 1000000. En cada lenguaje y tamaño se hacen dos calentamientos y cinco repeticiones desde la misma semilla. Se informa la mediana en milisegundos. Los relojes son `perf_counter_ns` y `System.nanoTime`. Se cronometra generación y conteo, incluyendo la creación del generador; se excluyen arranque del intérprete/JVM, compilación, pruebas estadísticas, figuras y escritura.

Los tiempos describen este código en este equipo y pueden variar entre corridas. Dos calentamientos no eliminan todos los efectos del JIT, sistema operativo o CPU. Las repeticiones temporales no son réplicas estadísticas independientes porque usan la misma semilla. El error de π puede subir entre tamaños: una reducción monótona no es una garantía. Un LCG con pares dependientes puede conservar un sesgo aunque se aumente N.

## Ejecutar Java de manera independiente

Desde la raíz en Linux/macOS:

```bash
mkdir -p java/build
javac --release 17 -d java/build java/src/ape6/*.java
java -cp java/build ape6.Main 10000 10 0.05 42 1664525 1013904223 4294967296 resultados_java 1000,10000,100000,1000000 5 2 pi
```

Orden de argumentos: `n k alpha semilla a c m salida tamanos_pi repeticiones calentamientos modo`. Use `sin_pi` como último argumento para omitir Monte Carlo. Java produce sus propias secuencias, frecuencias, pruebas y mediciones. La ejecución conjunta añade comparaciones y figuras.

## Verificación

Las pruebas automatizadas comprueban un vector LCG conocido, reinicio reproducible, pertenencia de valores en fronteras, las dos diferencias de KS, entradas inválidas, desbordamiento, un conteo de π calculado a mano y el ciclo que supera uniformidad pese a repetirse. Los estadísticos se contrastan con `scipy.stats.chisquare` y `kstest(method="asymp")`; las colas numéricas Java se contrastan con SciPy en 36 combinaciones. La ejecución conjunta añade la comparación completa de las tres secuencias y de los conteos de π.

Referencias de las funciones de validación: [Chi-cuadrado en SciPy](https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.chisquare.html), [KS en SciPy](https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.kstest.html) y [definición de KS en NIST](https://www.itl.nist.gov/div898/handbook/eda/section3/eda35g.htm).
