# Práctica 08 – Generación de variables aleatorias: Transformada Inversa

Asignatura: Simulación · Ciclo 5 · Unidad 2

## Arquitectura por responsabilidades

El código ya no es un script único: cada módulo/clase hace una sola cosa y el archivo
de entrada solo compone y delega.

### Python

| Archivo | Responsabilidad |
| --- | --- |
| `python/main.py` | **Punto de entrada** (`main()`); llama al orquestador. |
| `python/config.py` | Parámetros (N, semilla, λ, tasas) y rutas de salida. |
| `python/generador.py` | Generar uniformes U(0,1) con semilla. |
| `python/distribuciones.py` | Transformada Inversa: `X = −ln(1−U)/λ` y validación de λ. |
| `python/estadistica.py` | Medias, varianzas y errores porcentuales. |
| `python/graficos.py` | Construir y guardar los tres PNG. |
| `python/persistencia.py` | Escribir los CSV de resultados. |
| `python/consola.py` | Dar formato a la salida por pantalla. |
| `python/servicio.py` | Orquestar el caso de uso completo. |

### Java

| Archivo | Responsabilidad |
| --- | --- |
| `java/Main.java` | **Punto de entrada** (`public static void main`); delega en el orquestador. |
| `java/Configuracion.java` | Constantes y nombres de archivos. |
| `java/GeneradorUniformes.java` | `Random(42)` y generación de uniformes. |
| `java/TransformadaInversa.java` | Validar λ y calcular X. |
| `java/Estadisticas.java` | Medidas experimentales, teóricas y errores. |
| `java/HistogramaTexto.java` | Histogramas en consola. |
| `java/ReporteConsola.java` | Formato de la salida. |
| `java/ExportadorCSV.java` | Escritura de los CSV. |
| `java/ServicioPractica08.java` | Orquestador del caso de uso. |

## Estructura

```
APE8/
├── python/main.py + módulos         # Punto de entrada: main.py (función main())
├── java/Main.java + clases          # Punto de entrada: Main.java (método main)
├── resultados/                      # Gráficas PNG y tablas CSV generadas
├── requirements.txt
├── ejecutar.bat / ejecutar.sh
└── README.md
```

## Cómo ejecutar

**Python**
```
pip install -r requirements.txt
cd python
python main.py
```

**Java** (JDK 11+)
```
cd java
javac *.java
java Main
```
También funciona con `java Main.java` en JDK recientes; si ves caracteres
raros en consola usa `java -Dfile.encoding=UTF-8 Main`.

**Todo de una vez:** `./ejecutar.sh` (Linux) o `ejecutar.bat` (Windows).

## Método

Para la exponencial: F(x) = 1 − e^(−λx)  →  X = F⁻¹(U) = −ln(1 − U) / λ, con U ~ U(0,1) y λ > 0.

## Resultados (Python, semilla 42, N = 10 000)

| λ | Media teórica | Media exp. | Varianza teórica | Varianza exp. |
|---|---|---|---|---|
| 0.5 | 2.00 | 1.9877 | 4.00 | 4.0651 |
| 1.0 | 1.00 | 0.9939 | 1.00 | 1.0163 |
| 2.0 | 0.50 | 0.4969 | 0.25 | 0.2541 |

Errores porcentuales para λ = 0.5: media 0.614 %, varianza 1.628 %.
La salida y los CSV son idénticos a los de la versión de un solo archivo.

## Preguntas de control

1. **¿Por qué primero uniformes?** Porque U(0,1) es la fuente básica que los generadores pseudoaleatorios producen bien; además, si X tiene acumulada F continua, F(X) ~ U(0,1), por lo que X = F⁻¹(U) tiene exactamente la distribución F.
2. **Relación entre F y su inversa:** F lleva valores de x a probabilidades en [0,1]; F⁻¹ hace lo contrario: dada una probabilidad u devuelve el cuantil x tal que P(X ≤ x) = u.
3. **¿Por qué se concentra cerca de 0?** La densidad λe^(−λx) es máxima en x = 0 y decrece exponencialmente; además −ln(1−U) es pequeño para la mayoría de valores de U, y solo U cercano a 1 produce valores grandes.
4. **Efecto de aumentar λ:** la media 1/λ y la varianza 1/λ² disminuyen; la distribución se concentra más cerca de cero (eventos más frecuentes).
5. **Diferencias experimental vs. teórico:** la muestra es finita y aleatoria (error de muestreo ~ 1/√N); además el generador es pseudoaleatorio. Con más datos, el error disminuye.
6. **Ventajas de la Transformada Inversa:** es exacta, sencilla, usa un solo uniforme por valor, es fácil de implementar y permite reproducibilidad y técnicas de reducción de varianza (variables antitéticas); sirve cuando F⁻¹ tiene forma cerrada.
7. **Usos reales de la exponencial:** tiempo entre llegadas de clientes a una caja/cola, tiempo entre llamadas a un call center, tiempo entre fallas de un equipo, tiempo de atención en un servicio, tiempo entre llegadas de pacientes a emergencias.
