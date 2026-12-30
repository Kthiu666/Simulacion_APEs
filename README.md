# Simulación — e-Portafolio de Prácticas APE

Repositorio público de las prácticas de la asignatura **Simulación** de la Carrera de
**Computación** — Universidad Nacional de Loja.

| | |
|---|---|
| **Estudiante** | Katheryn M. Contento M. |
| **Docente** | Ing. José O. Guamán Q. |
| **Ciclo** | Quinto |
| **Repositorio** | https://github.com/Kthiu666/Simulacion_APEs (visibilidad pública) |

Este repositorio constituye el **e-portafolio** de la asignatura: reúne las diez
prácticas (APE 1 a APE 10), finalizadas y publicadas. Cada práctica se organiza en
una carpeta independiente con su código, dependencias, resultados y `README.md`
propio. Todas cuentan con pruebas automatizadas o con un ejecutor que verifica
sus resultados (ver [Pruebas y estado de verificación](#pruebas-y-estado-de-verificación)).

## Comprobación rápida de cualquier APE

1. Clonar el repositorio y entrar en la carpeta de la práctica:

   ```bash
   git clone https://github.com/Kthiu666/Simulacion_APEs.git
   cd Simulacion_APEs/APE5        # o cualquier APEn
   ```

2. Crear el entorno e instalar dependencias (ver [Instalación por práctica](#instalación-por-práctica)).
3. Ejecutar el comando indicado en la tabla siguiente.

| APE | Comando de ejecución (desde `APEn/`) | Pruebas / verificación |
|---|---|---|
| APE 1 | `python main.py` | `python -m unittest discover -s tests -v` |
| APE 2 | `python comparacion.py` y `python experimentos.py` | `python -m unittest discover -s tests -v` |
| APE 3 | `python -m streamlit run app.py` | `python -m unittest discover -s tests -v` |
| APE 4 | `python main.py --escenario normal` o `python escenarios.py` | `python -m unittest discover -s pruebas -v` |
| APE 5 | `./ejecutar.sh` o `python python/main.py` | `python -m unittest discover -s tests -v` |
| APE 6 | `python python/ejecutar.py` | `python -m unittest discover -s python/tests -t python -v` |
| APE 7 | `python3 scripts/ejecutar.py` | `python3 tests/verificar.py` |
| APE 8 | `./ejecutar.sh` | Ejecución completa Python + Java |
| APE 9 | `./ejecutar.sh` | Ejecución completa Python + Java (incluye prueba KS) |
| APE 10 | `python3 python/main.py` | Ejecución completa con comparación teórica |

## Prácticas incluidas

| APE | Tema | Tecnologías principales | Ejecución |
|---|---|---|---|
| [APE 1](APE1/README.md) | Índice de lluvia: comparación de un modelo base y otro ajustado | Python, Matplotlib | Consola y gráfica PNG |
| [APE 2](APE2/README.md) | Crecimiento poblacional: solución exponencial, modelo discreto, modelo estocástico y aproximación de Euler | Python, NumPy, Matplotlib | Consola, gráficas y CSV |
| [APE 3](APE3/README.md) | Cola M/M/1: comparación de métricas teóricas y simuladas | Python, SimPy, NumPy, Matplotlib, Streamlit | Dashboard web local |
| [APE 4](APE4/README.md) | Modelo SIR por agentes: escenarios y comparación entre Python y NetLogo | Python, SimPy, NumPy, Matplotlib, NetLogo | Consola, gráficas, CSV e interfaz NetLogo |
| [APE 5](APE5/README.md) | Generador Congruencial Lineal (LCG): implementación, período y semillas en Python y Java | Python, NumPy, Matplotlib, Java | Consola, CSV y gráficas PNG |
| [APE 6](APE6/README.md) | Validación de generadores LCG: Chi-cuadrado, Kolmogorov-Smirnov y Monte Carlo en Python y Java | Python, NumPy, SciPy, Matplotlib, pandas, Java | Consola, CSV, JSON y PNG |
| [APE 7](APE7/README.md) | Estimación de π por Monte Carlo: implementaciones equivalentes en Python y Java | Python, Java | Consola, CSV y gráficas PNG |
| [APE 8](APE8/README.md) | Transformada inversa: generación de uniformes y distribución exponencial | Python, NumPy, pandas, Matplotlib, Java | Consola, CSV y gráficas PNG |
| [APE 9](APE9/README.md) | Aceptación-rechazo de Von Neumann: distribuciones f(x)=2x y f(x)=3x² | Python, NumPy, SciPy, pandas, Matplotlib, Java, Jupyter | Consola, CSV, gráficas PNG y notebook |
| [APE 10](APE10/README.md) | Análisis y generación de nueve distribuciones de probabilidad (LCG) | Python, Matplotlib | Consola, CSV y gráficas PNG |

## Estructura del repositorio

```
Simulacion_APEs/
├── README.md          <- este documento
├── .gitignore         <- exclusiones globales del repositorio
├── APE1/              <- práctica 1: modelo meteorológico (índice de lluvia)
│   ├── main.py        <- punto de entrada
│   ├── config/        <- parámetros y umbrales
│   ├── src/           <- dominio, estrategias, servicios y vistas
│   ├── tests/         <- pruebas unittest del modelo y la clasificación
│   ├── requirements.txt
│   └── README.md      <- documentación completa de la práctica
├── APE2/              <- práctica 2: modelos de crecimiento poblacional
│   ├── modelos.py     <- los 4 modelos + estimación de r
│   ├── comparacion.py <- gráfica comparativa y CSV
│   ├── experimentos.py<- sensibilidad de r, sigma y dt
│   ├── resultados/    <- PNG y CSV de las ejecuciones
│   ├── tests/         <- pruebas unittest de los cuatro modelos
│   ├── requirements.txt
│   ├── .gitignore
│   └── README.md      <- documentación completa de la práctica
├── APE3/              <- práctica 3: cola M/M/1
│   ├── app.py         <- punto de entrada
│   ├── model/         <- simulación y métricas teóricas
│   ├── controller/    <- escenarios y coordinación
│   ├── view/          <- dashboard Streamlit
│   ├── tests/         <- pruebas unittest
│   ├── informe/       <- informe PDF, gráficas y resultados
│   ├── requirements.txt
│   └── README.md      <- documentación completa de la práctica
├── APE4/              <- práctica 4: modelo SIR por agentes
│   ├── main.py        <- simulación Python y exportación
│   ├── config.py      <- parámetros y perfiles de escenarios
│   ├── escenarios.py  <- generación de los tres escenarios Python
│   ├── comparar.py    <- comparación de CSV Python y NetLogo
│   ├── modelo/        <- población y transiciones SIR
│   ├── simulacion/    <- motor con SimPy
│   ├── resultados/    <- exportación, lectura y generación de gráficas
│   ├── netlogo/       <- modelo nativo y CSV de intercambio
│   ├── graficas/      <- curvas SIR y comparaciones
│   ├── pruebas/       <- pruebas unittest
│   ├── requirements.txt
│   └── README.md      <- documentación completa de la práctica
├── APE5/              <- práctica 5: generador congruencial lineal (LCG)
│   ├── python/        <- CLI y paquete modular (dominio, servicios, infraestructura y presentación)
│   ├── java/          <- implementación equivalente por capas en Java
│   ├── tests/         <- pruebas unittest (dominio, período y equivalencia Python/Java)
│   ├── resultados/    <- secuencias CSV, comparaciones, análisis de período y resumen
│   ├── graficas/      <- gráficas PNG de secuencia, distribución, semillas y períodos
│   ├── requirements.txt
│   ├── ejecutar.sh
│   ├── .gitignore
│   └── README.md      <- documentación completa de la práctica
├── APE6/              <- práctica 6: validación de generadores LCG
│   ├── configuraciones.json  <- diseño común para ambos lenguajes
│   ├── python/        <- código, dependencias y pruebas unitarias
│   ├── java/          <- fuentes y verificación en Java
│   ├── resultados/    <- CSV, JSON y PNG de las tres configuraciones
│   ├── .gitignore
│   └── README.md      <- documentación completa de la práctica
├── APE7/              <- práctica 7: estimación de π con Monte Carlo
│   ├── python/        <- generador, simulación, experimento y CLI
│   ├── java/          <- implementación equivalente
│   ├── scripts/       <- ejecutor de la práctica
│   ├── tests/         <- verificaciones automatizadas
│   ├── resultados/    <- CSV, secuencias, tiempos y registros
│   ├── docs/figuras/  <- gráficas estáticas
│   ├── requirements.txt
│   ├── requirements-lock.txt
│   ├── .gitignore
│   └── README.md      <- documentación completa de la práctica
├── APE8/              <- práctica 8: transformada inversa (uniformes y exponencial)
│   ├── python/        <- configuración, generador, transformada, estadística y vistas
│   ├── java/          <- clases equivalentes en Java
│   ├── resultados/    <- CSV y PNG de las ejecuciones
│   ├── requirements.txt
│   ├── ejecutar.sh / ejecutar.bat
│   ├── .gitignore
│   └── README.md      <- documentación completa de la práctica
├── APE9/              <- práctica 9: aceptación-rechazo de Von Neumann
│   ├── python/        <- dominio, servicios, vistas y configuración
│   ├── java/          <- clases equivalentes en Java
│   ├── practica09.ipynb <- versión autocontenida para Jupyter / Colab
│   ├── resultados/    <- CSV y PNG de las ejecuciones
│   ├── requirements.txt
│   ├── ejecutar.sh
│   ├── .gitignore
│   └── README.md      <- documentación completa de la práctica
└── APE10/             <- práctica 10: generación de nueve distribuciones
    ├── python/        <- modelo, vista y controlador
    ├── resultados/    <- CSV de medidas, histogramas y convergencia
    ├── graficas/      <- PNG de las distribuciones, convergencia y diseño arquitectónico
    ├── requirements.txt
    ├── .gitignore
    └── README.md      <- documentación completa de la práctica
```

## Requisitos generales

* Python con soporte para las versiones del `requirements.txt` de cada APE.
  Los entornos locales usados en la comprobación son **Python 3.14.7** para
  APE 1, 2, 3, 5, 8, 9 y 10, **Python 3.12.14** para APE 6 y **Python 3.12.15**
  para APE 4 y APE 7.
* `pip` y el módulo `venv` disponibles en el intérprete elegido.
* **JDK 17 o superior**, con `java` y `javac` en PATH, para APE 5, 6, 7, 8 y 9.
* **NetLogo 7.0.4 o compatible** para abrir y ejecutar el modelo nativo de APE 4.

Cada APE tiene su propio `requirements.txt`. Utiliza un entorno virtual
independiente para evitar conflictos entre las versiones de sus dependencias.

## Instalación por práctica

Desde la raíz del repositorio, entra en la carpeta que quieras preparar
(`APE1`, `APE2`, `APE3`, `APE4`, `APE5`, `APE6`, `APE7`, `APE8`, `APE9` o `APE10`).
Por ejemplo:

```bash
cd APE3
```

En Linux / macOS, crea y activa el entorno con el intérprete elegido:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

En Windows (PowerShell):

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

Con el entorno activado, instala las dependencias de esa carpeta:

```bash
python -m pip install -r requirements.txt
```

Si ya tienes un entorno preparado, actívalo sin recrearlo. En este equipo,
APE 2 y APE 10 usan la carpeta `venv` (`source venv/bin/activate` en Linux / macOS o
`.\venv\Scripts\Activate.ps1` en PowerShell); los demás usan `.venv`.
Al cambiar de práctica, ejecuta `deactivate`, entra en su carpeta y activa
el entorno correspondiente. APE 6 instala sus dependencias desde
`python/requirements.txt`; APE 7 no necesita paquetes externos para la
simulación, y sus archivos `requirements*.txt` solo documentan el entorno
usado para generar figuras e informes.

## Ejecución y resultados

Los siguientes comandos se ejecutan desde la carpeta de cada APE, con su
entorno activado.

### APE 1 — Índice de lluvia

```bash
python main.py
```

Imprime las tablas del modelo base y del modelo ajustado para los nueve
registros entre las 06:00 y las 22:00. Guarda la comparación en
`APE1/grafica_simulacion.png`.

### APE 2 — Crecimiento poblacional

```bash
python comparacion.py
python experimentos.py
```

La comparación genera `APE2/resultados/comparacion.csv` y
`APE2/resultados/comparacion.png`, e imprime las poblaciones finales y sus
errores. Los experimentos generan gráficas de sensibilidad de la tasa `r`,
el ruido `sigma` y el paso `dt` en `APE2/resultados/`.
Ambos comandos admiten `--mostrar` para abrir sus figuras.
La comparación implementada usa `sigma = 30`, `dt = 0.1` y semilla `42`.

### APE 3 — Cola M/M/1

```bash
python -m streamlit run app.py
```

Abre la dirección local que indique Streamlit, normalmente
`http://localhost:8501`. Selecciona el escenario, la cantidad de clientes y
la semilla; pulsa **Iniciar simulación** para ver métricas y gráficas.
La interfaz permite comparar los tres escenarios. Los materiales de referencia
del informe están en `APE3/informe/`.
El servidor permanece activo hasta detenerlo con `Ctrl+C` en la terminal.

### APE 4 — Modelo SIR

Para ejecutar un perfil en Python:

```bash
python main.py --escenario normal
```

También están disponibles `--escenario malo` y `--escenario favorable`.
Cada perfil guarda `resultados_python.csv` y `parametros_python.csv` en
`APE4/netlogo/escenarios/<caso>/`, y `sir_evolucion.png` en
`APE4/graficas/escenarios/<caso>/`.
Sin argumentos, `python main.py` usa el caso normal y guarda los CSV en
`APE4/netlogo/` y la gráfica en `APE4/graficas/`.

Para generar los tres perfiles Python y su resumen conjunto:

```bash
python escenarios.py
```

El resumen y la gráfica conjunta quedan en `APE4/graficas/escenarios/`.
Las ejecuciones repetidas sobrescriben las salidas del mismo caso.

Para usar NetLogo, abre `APE4/netlogo/modelo_sir_netlogo.nlogox`:

1. Selecciona **MALO**, **NORMAL APE** o **FAVORABLE**.
2. Pulsa **EJECUTAR / PAUSAR** o **UN PASO** para ejecutar el modelo nativo.
3. Usa **CARGAR PYTHON** y **COMPARAR** para contrastar las curvas del caso.
4. Pulsa **EXPORTAR NETLOGO** para guardar su corrida y sus parámetros.

Después de exportar el mismo caso desde NetLogo, genera la comparación externa
desde `APE4/`, por ejemplo:

```bash
python comparar.py --carpeta netlogo/escenarios/normal
```

La figura se guarda en `APE4/graficas/escenarios/normal/comparacion_python_netlogo.png`.
La comparación requiere los CSV de ambas herramientas con los mismos parámetros.
Consulta el [README de APE 4](APE4/README.md) para corridas personalizadas.

### APE 5 — Generador Congruencial Lineal (LCG)

Con el entorno activado y `java` y `javac` en PATH:

```bash
./ejecutar.sh
```

O directamente:

```bash
python python/main.py
```

Genera 10 000 valores con `a = 1664525`, `c = 1013904223`, `m = 2^32` para la
semilla principal (`12345`) y la alternativa (`54321`) en Python y Java, verifica
la coincidencia exacta de ambas secuencias, analiza el período mediante el teorema
de Hull–Dobell y casos empíricos de contraste, guarda los CSV en `APE5/resultados/`
y las figuras en `APE5/graficas/`. Consulta el [README de APE 5](APE5/README.md)
para las tablas comparativas, conclusiones, preguntas de control y opciones CLI.

### APE 6 — Validación de generadores LCG

Con el entorno activado y `java` y `javac` en PATH:

```bash
python python/ejecutar.py
```

Compila las clases Java, ejecuta los tres casos de `configuraciones.json` en
ambos lenguajes, compara estados, frecuencias, estadísticos y decisiones, y
escribe todo en `APE6/resultados/`. Otras opciones útiles:

```bash
python python/ejecutar.py --sin-pi --salida resultados_solo_uniformidad
python python/ejecutar.py --config configuraciones.json --salida resultados_nuevos
```

Cada ejecución con la misma salida sobrescribe los archivos anteriores.
Consulta el [README de APE 6](APE6/README.md) para los argumentos completos y
la interpretación de las pruebas.

### APE 7 — Estimación de π con Monte Carlo

```bash
python3 scripts/ejecutar.py
```

Compila Java, ejecuta ambos programas con la semilla 2026, guarda los CSV en
`APE7/resultados/`, verifica la equivalencia y ejecuta las pruebas. Para cambiar
los parámetros de la corrida:

```bash
python3 scripts/ejecutar.py --semilla 2026 --repeticiones 7
```

También se pueden ejecutar por separado `python3 python/main.py` y
`java -cp build Main`, después de compilar con
`javac -encoding UTF-8 -d build java/*.java`. Consulta el
[README de APE 7](APE7/README.md) para las opciones de cada programa.

### APE 8 — Transformada inversa

```bash
./ejecutar.sh
```

Ejecuta primero Python y luego Java; ambos generan los CSV y los PNG en
`APE8/resultados/`. Para ejecutarlos por separado:

```bash
cd python && python main.py
cd ../java && javac *.java && java Main
```

Consulta el [README de APE 8](APE8/README.md) para el método y las preguntas
de control.

### APE 9 — Aceptación-rechazo de Von Neumann

```bash
./ejecutar.sh
```

Ejecuta la versión Python (tablas, gráficas y prueba de Kolmogorov-Smirnov) y
la versión Java; los resultados quedan en `APE9/resultados/`. La versión
autocontenida está en `APE9/practica09.ipynb` y se puede abrir con Jupyter o
subir a Google Colab. Consulta el [README de APE 9](APE9/README.md) para el
método y los casos `f(x)=2x` y `f(x)=3x²`.

### APE 10 — Generación de nueve distribuciones

```bash
python3 python/main.py
```

Genera 10 000 valores de cada una de las nueve distribuciones a partir de un LCG
propio (semilla 12345), compara media y varianza con los valores teóricos, estudia
la convergencia con el tamaño de muestra y guarda las gráficas en `APE10/graficas/`
y los CSV en `APE10/resultados/`. Al final abre las 11 gráficas; el programa termina
al cerrarlas. Los parámetros se cambian en `APE10/python/modelo/parametros.py`.
Consulta el [README de APE 10](APE10/README.md) para el detalle de cada método.

## Pruebas y estado de verificación

Comprobación integral local del **29 de diciembre de 2026** sobre las diez prácticas
del repositorio (APE 1 a APE 10), verificando su ejecución completa y las suites
automatizadas disponibles (**92 pruebas aprobadas** en total):

| APE | Resultado comprobado | Pruebas automatizadas |
|---|---|---|
| APE 1 | Ejecución completa de `main.py`: tablas y gráfica PNG generadas | 10 pruebas aprobadas |
| APE 2 | Ejecución completa de `comparacion.py` y `experimentos.py`: CSV y gráficas generados | 6 pruebas aprobadas |
| APE 3 | La interfaz carga y el botón de simulación funciona mediante AppTest de Streamlit | 20 pruebas aprobadas |
| APE 4 | Motor Python (`escenarios.py`) y gráficas de los tres escenarios comprobados | 32 pruebas aprobadas; ejecución nativa en NetLogo requiere abrir el archivo `.nlogox` |
| APE 5 | Secuencias de 10 000 valores con semillas `12345` y `54321` idénticas entre Python y Java (`0.00e+00`), análisis de período y cuatro gráficas PNG generadas | 12 pruebas aprobadas |
| APE 6 | Tres configuraciones con estados, frecuencias, estadísticos y decisiones idénticos entre Python y Java; estimación de π verificada | 8 pruebas aprobadas |
| APE 7 | 20 estados, conteos, π y errores coincidentes entre Python y Java en los cuatro tamaños | 4 pruebas aprobadas |
| APE 8 | Python y Java compilan y ejecutan; los CSV y PNG generados coinciden con la semilla 42 | Verificación mediante ejecución completa Python + Java |
| APE 9 | Python y Java compilan y ejecutan; las tablas, gráficas y prueba KS se reproducen sin errores | Verificación mediante ejecución completa Python + Java |
| APE 10 | Python genera las nueve distribuciones (10 000 valores cada una), sus medidas, convergencia y 11 gráficas PNG | Verificación mediante ejecución completa y contraste teórico |

Para repetir las suites disponibles, desde la carpeta indicada y con su
entorno activado:

```bash
# Desde APE1/, APE2/, APE3/ o APE5/
python -m unittest discover -s tests -v
```

```bash
# Desde APE4/
python -m unittest discover -s pruebas -v
```

```bash
# Desde APE6/
python -m unittest discover -s python/tests -t python -v
```

```bash
# Desde APE7/
python3 tests/verificar.py
```

Estas comprobaciones terminaron y no dejaron aplicaciones abiertas. Un resultado
verificado no significa que el proyecto siga ejecutándose: APE 1, 2, 5, 6, 7, 8 y 9
y el motor Python de APE 4 terminan al generar sus salidas; APE 10 termina al cerrar
sus gráficas; el dashboard de APE 3 requiere mantener Streamlit activo y la interfaz
de APE 4 requiere abrir NetLogo.

## Convenciones para nuevas prácticas

Al agregar una nueva APE:

1. Crear la carpeta `APEn/` en la raíz del repositorio.
2. Incluir al menos: código fuente, `requirements.txt`, `.gitignore` propio y
   `README.md` con descripción, objetivos, instalación y uso.
3. Mantener la arquitectura **MVC** (`model/`, `controller/`, `view/`) cuando
   la práctica tenga interfaz.
4. Incluir pruebas automatizadas y documentar su carpeta (`tests/` o `pruebas/`)
   y el comando de ejecución con `python -m unittest discover`.
5. Agregar una fila en la tabla de prácticas de este archivo.
6. Usar mensajes de commit con el prefijo del APE, por ejemplo
   `feat(ape4): ...`, `docs(ape3): ...`.

## Asignatura

- **Asignatura:** Simulación
- **Carrera:** Computación — Universidad Nacional de Loja
- **Ciclo:** Quinto
- **Docente:** Ing. José O. Guamán Q.
- **Estudiante:** Katheryn M. Contento M.

## Declaración del uso de inteligencia artificial

La asistencia de IA (OpenCode) se utilizó para la redacción de documentación y
el apoyo al desarrollo. Todo el análisis, los cálculos, las ejecuciones y la
validación de resultados fueron realizados por los integrantes del grupo.
