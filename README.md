# Simulación — Prácticas APE

Repositorio de las prácticas de la asignatura **Simulación** de la Carrera de
**Computación** — Universidad Nacional de Loja.

Cada práctica (APE) se organiza en una carpeta independiente con su código,
dependencias y documentación propia. La disponibilidad de pruebas automatizadas
se detalla en la sección de comprobaciones.

## Prácticas incluidas

| APE | Tema | Tecnologías principales | Ejecución |
|---|---|---|---|
| [APE 1](APE1/README.md) | Índice de lluvia: comparación de un modelo base y otro ajustado | Python, Matplotlib | Consola y gráfica PNG |
| [APE 2](APE2/README.md) | Crecimiento poblacional: solución exponencial, modelo discreto, modelo estocástico y aproximación de Euler | Python, NumPy, Matplotlib | Consola, gráficas y CSV |
| [APE 3](APE3/README.md) | Cola M/M/1: comparación de métricas teóricas y simuladas | Python, SimPy, NumPy, Matplotlib, Streamlit | Dashboard web local |
| [APE 4](APE4/README.md) | Modelo SIR por agentes: escenarios y comparación entre Python y NetLogo | Python, SimPy, NumPy, Matplotlib, NetLogo | Consola, gráficas, CSV e interfaz NetLogo |
| [APE 6](APE6/README.md) | Validación de generadores LCG: Chi-cuadrado, Kolmogorov-Smirnov y Monte Carlo en Python y Java | Python, NumPy, SciPy, Matplotlib, pandas, Java | Consola, CSV, JSON y PNG |
| [APE 7](APE7/README.md) | Estimación de π por Monte Carlo: implementaciones equivalentes en Python y Java | Python, Java | Consola, CSV y gráficas PNG |

## Estructura del repositorio

```
Simulacion_APEs/
├── README.md          <- este documento
├── .gitignore         <- exclusiones globales del repositorio
├── APE1/              <- práctica 1: modelo meteorológico (índice de lluvia)
│   ├── main.py        <- punto de entrada
│   ├── config/        <- parámetros y umbrales
│   ├── src/           <- dominio, estrategias, servicios y vistas
│   ├── tests/         <- archivo de pruebas actualmente vacío
│   ├── requirements.txt
│   └── README.md      <- documentación completa de la práctica
├── APE2/              <- práctica 2: modelos de crecimiento poblacional
│   ├── modelos.py     <- los 4 modelos + estimación de r
│   ├── comparacion.py <- gráfica comparativa y CSV
│   ├── experimentos.py<- sensibilidad de r, sigma y dt
│   ├── resultados/    <- PNG y CSV de las ejecuciones
│   ├── requirements.txt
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
├── APE6/              <- práctica 6: validación de generadores LCG
│   ├── configuraciones.json  <- diseño común para ambos lenguajes
│   ├── python/        <- código, dependencias y pruebas unitarias
│   ├── java/          <- fuentes y verificación en Java
│   ├── resultados/    <- CSV, JSON y PNG de las tres configuraciones
│   ├── .gitignore
│   └── README.md      <- documentación completa de la práctica
└── APE7/              <- práctica 7: estimación de π con Monte Carlo
    ├── python/        <- generador, simulación, experimento y CLI
    ├── java/          <- implementación equivalente
    ├── scripts/       <- ejecutor de la práctica
    ├── tests/         <- verificaciones automatizadas
    ├── resultados/    <- CSV, secuencias, tiempos y registros
    ├── docs/figuras/  <- gráficas estáticas
    ├── requirements.txt
    ├── requirements-lock.txt
    ├── .gitignore
    └── README.md      <- documentación completa de la práctica
```

## Requisitos generales

* Python con soporte para las versiones del `requirements.txt` de cada APE.
  Los entornos locales usados en la comprobación son **Python 3.14.7** para
  APE 1, 2 y 3, **Python 3.12.14** para APE 6 y **Python 3.12.15** para APE 4
  y APE 7.
* `pip` y el módulo `venv` disponibles en el intérprete elegido.
* **JDK 17 o superior**, con `java` y `javac` en PATH, para APE 6 y APE 7.
* **NetLogo 7.0.4 o compatible** para abrir y ejecutar el modelo nativo de APE 4.

Cada APE tiene su propio `requirements.txt`. Utiliza un entorno virtual
independiente para evitar conflictos entre las versiones de sus dependencias.

## Instalación por práctica

Desde la raíz del repositorio, entra en la carpeta que quieras preparar
(`APE1`, `APE2`, `APE3`, `APE4`, `APE6` o `APE7`). Por ejemplo:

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
APE 2 usa la carpeta `venv` (`source venv/bin/activate` en Linux / macOS o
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

## Pruebas y estado de verificación

Comprobación local del **26 de octubre de 2026** para APE 1-4 y del
**20 de noviembre de 2026** para APE 6 y APE 7:

| APE | Resultado comprobado | Pruebas automatizadas |
|---|---|---|
| APE 1 | Ejecución completa de `main.py`: tablas y gráfica PNG generadas | `tests/test_simulator.py` está vacío; no hay pruebas ejecutables |
| APE 2 | Comparación de los cuatro modelos: valores finales, CSV y gráfica generados | No tiene una suite automatizada; se comprobó la ejecución de la comparación |
| APE 3 | La interfaz carga y el botón de simulación funciona mediante AppTest de Streamlit | 20 pruebas aprobadas |
| APE 4 | Motor Python y gráficas de los tres escenarios comprobados | 32 pruebas aprobadas; ejecución nativa en NetLogo pendiente de verificar en esta revisión |
| APE 6 | Tres configuraciones con estados, frecuencias, estadísticos y decisiones idénticos entre Python y Java; estimación de π verificada | 8 pruebas aprobadas |
| APE 7 | 20 estados, conteos, π y errores coincidentes entre Python y Java en los cuatro tamaños | 4 pruebas aprobadas |

Para repetir las suites disponibles, desde la carpeta indicada y con su
entorno activado:

```bash
# Desde APE3/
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
verificado no significa que el proyecto siga ejecutándose: APE 1, 2, 6 y 7 y el
motor Python de APE 4 terminan al generar sus salidas; el dashboard de APE 3
requiere mantener Streamlit activo y la interfaz de APE 4 requiere abrir NetLogo.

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
- **Carrera:** Computación
- **Ciclo:** Quinto
- **Docente:** Ing. José O. Guamán Q.

## Declaración del uso de inteligencia artificial

La asistencia de IA (OpenCode) se utilizó para la redacción de documentación y
el apoyo al desarrollo. Todo el análisis, los cálculos, las ejecuciones y la
validación de resultados fueron realizados por los integrantes del grupo.
