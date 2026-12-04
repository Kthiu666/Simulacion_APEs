# Práctica 09 – Aceptación-Rechazo de Von Neumann

Asignatura: Simulación · Ciclo 5 · Unidad 2

## Estructura
El código está separado por responsabilidades; los puntos de entrada solo orquestan.
```
APE9/
├── python/
│   ├── main.py                # Punto de entrada: orquesta simulación, vista, CSV y gráficas
│   ├── config/settings.py     # Semilla, tamaños y rutas de salida
│   └── src/
│       ├── domain/casos.py        # Densidad, propuesta, M, CDF y valores teóricos
│       ├── services/simulador.py  # Aceptación-rechazo y tabla de estadísticas
│       ├── services/almacenamiento.py  # Escritura de CSV
│       ├── services/graficador.py      # Gráficas PNG
│       └── views/consola.py           # Impresión de resultados
├── practica09.ipynb         # Versión autocontenida para Jupyter / Google Colab
├── java/
│   ├── Main.java            # Punto de entrada: solo orquestación
│   ├── config/Configuracion.java
│   ├── model/Caso.java, model/Resultado.java
│   ├── service/Simulador.java, service/RepositorioCsv.java
│   └── view/ConsolaView.java
├── resultados/              # Gráficas PNG y tablas CSV ya generadas
├── requirements.txt
└── ejecutar.sh
```

## Cómo ejecutar
**Python:** `pip install -r requirements.txt` → `cd python` → `python main.py`
**Notebook:** `jupyter notebook practica09.ipynb` (o subirlo a Google Colab).
**Java (JDK 11+):** `cd java` → `javac Main.java` → `java Main`

## Método
Candidato X ~ g(x) = U(0,1) y U ~ U(0,1). Se acepta X si U ≤ f(X)/(M·g(X)).
- Principal: f(x)=2x, M=2, criterio **U ≤ X**, eficiencia teórica 50 %.
- Complementaria: f(x)=3x², M=3, criterio **U ≤ X²**, eficiencia teórica 33.33 %.

La versión de Python genera: histograma de aceptados con la curva teórica f(x), dispersión de aceptados/rechazados, comparación de eficiencia vs. N, y una prueba de Kolmogorov-Smirnov (SciPy) como validación adicional.

## Resultados (Python, semilla 42)
**f(x) = 2x** (eficiencia teórica 50 %)

| Candidatos | Aceptados | Rechazados | Eficiencia |
|---:|---:|---:|---:|
| 1000 | 491 | 509 | 49.10 % |
| 5000 | 2454 | 2546 | 49.08 % |
| 10000 | 5009 | 4991 | 50.09 % |

**f(x) = 3x²** (eficiencia teórica 33.33 %)

| Candidatos | Aceptados | Rechazados | Eficiencia |
|---:|---:|---:|---:|
| 1000 | 320 | 680 | 32.00 % |
| 5000 | 1573 | 3427 | 31.46 % |
| 10000 | 3402 | 6598 | 34.02 % |

Nota: los valores varían con la semilla (Python y Java usan generadores distintos); la eficiencia oscila alrededor de la teórica por variabilidad de muestreo. Los p-valores de KS cercanos a 0.04–0.05 en dos corridas de f(x)=2x son esperables por azar al hacer varias pruebas; no indican un error del algoritmo.

## Preguntas de control
1. **Fundamento matemático:** si f(x) ≤ M·g(x) para todo x, al generar X~g y aceptarlo con probabilidad f(X)/(M·g(X)), los valores aceptados tienen densidad exactamente f. Equivale a muestrear puntos uniformes bajo la curva M·g y quedarse con los que caen bajo f.
2. **¿Por qué M?** Garantiza que M·g(x) envuelva a f(x) (f/(M·g) ≤ 1), de modo que la razón de aceptación sea una probabilidad válida.
3. **¿Qué es U?** Es la variable uniforme que simula la decisión de aceptar: se compara con la probabilidad de aceptación f(X)/(M·g(X)); U ≤ ese valor ocurre justamente con esa probabilidad.
4. **¿Por qué se rechazan candidatos?** Porque la propuesta g no coincide con f: donde g es mayor que f/M se generan más candidatos de los que la distribución objetivo necesita, y el sobrante se descarta (en f=2x, valores cerca de 0 se rechazan más).
5. **Relación M–eficiencia:** E = 1/M. Cuanto mayor M, más rechazos: M=2 → 50 %, M=3 → 33.33 %.
6. **Propuesta muy distinta de la objetivo:** exige un M grande, baja la eficiencia, aumenta el costo computacional; si no existe M finito (colas más pesadas en f que en g) el método no es aplicable.
7. **Más muestras → precisión:** la eficiencia experimental, la media y la varianza se acercan a los valores teóricos (error de muestreo ~ 1/√N) y el histograma se ajusta mejor a f(x).
8. **¿Cuándo preferir aceptación-rechazo?** Cuando la CDF no se puede invertir analíticamente (o es costosa de invertir), cuando f se conoce solo salvo una constante de normalización, o en distribuciones multivariadas.
