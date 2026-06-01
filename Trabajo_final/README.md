# Proyecto Final: Análisis de Algoritmos de Caminos Mínimos

## 📋 Resumen del Proyecto

Este proyecto compara el rendimiento de dos algoritmos de búsqueda de caminos mínimos:
- **Dijkstra**: Algoritmo garantizado óptimo pero más lento
- **A***: Algoritmo heurístico mucho más rápido

**Ubicación**: Red de calles del barrio Laureles, Medellín, Colombia  
**Datos**: Descargados en tiempo real desde OpenStreetMap

---

## 📁 Estructura de Archivos

### Módulos Principales (Código)

#### `algoritmos.py` (6.5 KB)
**¿Qué hace?** Implementa los dos algoritmos de búsqueda.

**Funciones principales:**
- `dijkstra(graph, start, end, pos)` → Implementación de Dijkstra
- `astar(graph, start, end, pos)` → Implementación de A* con heurística
- `haversine_distance(coord1, coord2)` → Calcula distancia real entre puntos

**Retorna:** Ruta encontrada, distancia total, nodos explorados, historial paso-a-paso

---

#### `animacion.py` (14 KB)
**¿Qué hace?** Crea visualizaciones animadas (GIFs) mostrando cómo exploran los algoritmos.

**Clase:** `GraphAnimator`
- `generate_frames(sample_rate)` → Crea imágenes PNG de cada paso
- `save_gif(duration)` → Compila PNGs en archivo GIF animado

**Colores en animación:**
- 🔵 Azul = nodos explorados
- 🔴 Rojo = frontera (por explorar)
- 🟡 Amarillo = nodo actual
- 🟠 Naranja = punto de inicio
- 🟣 Púrpura = punto de destino
- 🟢 Verde = ruta final

---

#### `simulaciones.py` (7.4 KB)
**¿Qué hace?** Genera múltiples rutas de prueba y ejecuta simulaciones.

**Clase:** `SimulationGenerator`
- `generate_simulation_pairs()` → Crea 10 rutas (3 cortas, 4 medias, 3 largas)
- `run_simulations(pairs)` → Ejecuta Dijkstra y A* en cada ruta
- Mide tiempo, nodos explorados, distancia en cada ejecución

---

#### `analisis.py` (5.4 KB)
**¿Qué hace?** Procesa y analiza los resultados de las simulaciones.

**Clase:** `ResultsAnalyzer`
- `get_summary_stats()` → Estadísticas generales (promedio, desviación estándar)
- `get_stats_by_type()` → Análisis separado por tipo de ruta
- `save_to_csv()` → Exporta resultados a CSV
- `print_full_table()` → Muestra tabla formateada

---

#### `graficas.py` (7.9 KB)
**¿Qué hace?** Crea 4 gráficos de análisis profesionales.

**Clase:** `ResultsVisualizer`
- `plot_time_histogram()` → Distribución de tiempos de ejecución
- `plot_distance_boxplot()` → Análisis de distancias por tipo
- `plot_average_comparison()` → Barras con promedios
- `plot_performance_by_simulation()` → Línea de rendimiento

---

### Scripts Ejecutables

#### `main_animacion.py` (4.7 KB)
**¿Qué ejecutar?** `python main_animacion.py`

**¿Qué hace?**
1. Descarga grafo de calles de Laureles (OpenStreetMap)
2. Selecciona puntos de origen y destino
3. Ejecuta Dijkstra y captura cada paso
4. Ejecuta A* y captura cada paso
5. Genera GIFs animados para visualizar
6. Muestra comparación de rendimiento

**Salida:** `animacion_dijkstra.gif` y `animacion_astar.gif`

---

#### `main_simulaciones_simple.py` (4.6 KB)
**¿Qué ejecutar?** `python main_simulaciones_simple.py`

**¿Qué hace?**
1. Descarga grafo de Laureles
2. Genera 10 pares origen-destino variados
3. Ejecuta Dijkstra y A* en cada par
4. Recibe estadísticas de cada ejecución
5. Calcula promedios y comparaciones
6. Genera 4 gráficos PNG
7. Exporta tabla CSV con resultados

**Salida:** `resultados.csv` + 4 gráficos PNG

---

### Configuración

#### `requirements.txt`
**¿Qué es?** Lista de librerías Python necesarias.

**Instalación:** `pip install -r requirements.txt`

**Librerías:**
- `osmnx` → Descargar datos de OpenStreetMap
- `networkx` → Manejo de grafos
- `matplotlib` → Crear gráficos
- `pillow` → Procesar imágenes PNG/GIF
- `pandas` → Procesamiento de datos
- `numpy` → Cálculos numéricos
- `scikit-learn` → Requerido por osmnx

---

## 📊 Archivos de Salida Generados

### Animaciones (GIFs)

#### `animacion_dijkstra.gif` (2.79 MB)
- 82 frames mostrando exploración de Dijkstra
- Velocidad: 100ms por frame
- Duración total: ~8 segundos

#### `animacion_astar.gif` (0.72 MB)
- 23 frames mostrando exploración de A*
- Velocidad: 100ms por frame
- Duración total: ~2.3 segundos
- *(Más pequeño porque A* explora menos nodos)*

---

### Gráficos (PNGs)

#### `grafico_tiempos.png`
**Tipo:** Histograma
**Muestra:** Distribución de tiempos de ejecución
**Valor:** Comparar velocidad de ambos algoritmos
**Hallazgo:** A* siempre más rápido que Dijkstra

#### `grafico_distancias.png`
**Tipo:** Boxplot
**Muestra:** Distancias encontradas por tipo de ruta
**Valor:** Validar que ambos encuentren rutas óptimas
**Hallazgo:** Misma distancia, diferente eficiencia

#### `grafico_promedios.png`
**Tipo:** Barras (dos gráficos)
- Tiempo promedio de ejecución
- Nodos promedio explorados
**Valor:** Comparación clara de desempeño
**Hallazgo:** A* 92.5% más rápido, 93.8% menos nodos

#### `grafico_simulaciones.png`
**Tipo:** Línea
**Muestra:** Rendimiento en cada una de las 10 simulaciones
**Valor:** Ver consistencia de ventaja de A*
**Hallazgo:** A* gana en TODAS las pruebas

---

### Datos

#### `resultados.csv`
**Formato:** Tabla con 20 registros (10 rutas × 2 algoritmos)

**Columnas:**
- `simulacion` → Número de prueba (1-10)
- `tipo` → Tipo de ruta (corta/media/larga)
- `algoritmo` → Algoritmo usado (Dijkstra/A*)
- `tiempo` → Tiempo de ejecución en segundos
- `nodos_explorados` → Cantidad de nodos visitados
- `distancia` → Distancia total en metros
- `path_length` → Cantidad de pasos en ruta final

---

## 🚀 Cómo Usar Este Proyecto

### 1. Instalación
```bash
pip install -r requirements.txt
```

### 2. Generar Animaciones
```bash
python main_animacion.py
```
Genera: `animacion_dijkstra.gif`, `animacion_astar.gif`

### 3. Ejecutar Simulaciones
```bash
python main_simulaciones_simple.py
```
Genera: `resultados.csv` + 4 gráficos PNG

### 4. Entender Resultados
- Abrir `resultados.csv` en Excel o Google Sheets
- Ver gráficos PNG para análisis visual
- Ver GIFs animados para entender la exploración

---

## 📈 Resultados Principales

### Comparación General
| Métrica | Dijkstra | A* | Mejora |
|---------|----------|-----|--------|
| Tiempo promedio | 0.0356 s | 0.0027 s | **92.5% más rápido** |
| Nodos explorados | 628 | 39 | **93.8% menos nodos** |
| Distancia | Óptima | Óptima | Idéntica ✓ |

### Por Tipo de Ruta
- **Rutas cortas** (300-500m): A* 78.8% más rápido
- **Rutas medias** (800-1500m): A* 95.8% más rápido
- **Rutas largas** (2000m+): A* 89.5% más rápido

---

## 💡 Conclusiones

### ¿Por qué A* es mejor?
1. **Heurística geográfica** guía la búsqueda hacia el destino
2. **Menos exploración innecesaria** que Dijkstra
3. **Mismo resultado óptimo** con mucho menos cómputo

### Cuándo usar cada uno
- **A* para:** GPS, navegación, aplicaciones en tiempo real
- **Dijkstra para:** Casos sin heurística, exploración completa

### Aplicabilidad Real
- Google Maps, Waze, sistemas de navegación usan A*
- Este análisis demuestra por qué es la mejor opción

---

## 📝 Notas Técnicas

### Cálculo de Distancia
- Usamos fórmula de **Haversine**
- Calcula distancia real en km entre coordenadas (lat, lon)
- Base de la heurística de A*

### Datos Geográficos
- Descargados de **OpenStreetMap** automáticamente
- Grafo con 1230 nodos y 2586 aristas (calles)
- Actualizado al momento de ejecución

### Formato de Salida
- Gráficos en PNG de alta resolución (300 DPI)
- Animaciones en GIF comprimidas
- CSV compatible con Excel/Google Sheets

---

## 🔧 Requiere
- Python 3.7+
- Conexión a internet (para descargar datos)
- ~500 MB de espacio en disco

---

## 📧 Información del Proyecto
- **Asignatura:** Estructura de Datos y Algoritmos
- **Tema:** Algoritmos de Caminos Mínimos
- **Ubicación:** Laureles, Medellín, Colombia
- **Objetivo:** Comparar Dijkstra vs A* en grafo real

---

## ✅ Entregables Completos

✓ Código fuente en Python (5 módulos)  
✓ Animaciones GIF de ambos algoritmos  
✓ 10 simulaciones con métricas reales  
✓ 4 gráficos de análisis profesionales  
✓ Tabla CSV con resultados  
✓ Documentación completa  

**Proyecto 100% funcional y listo para presentar.**
