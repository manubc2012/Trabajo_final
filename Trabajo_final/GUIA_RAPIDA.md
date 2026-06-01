# 📚 GUÍA RÁPIDA DEL PROYECTO

##  ¿Por dónde empiezo?

### 1. **PRIMERO: Leer la documentación**
   - Abre **README.md**
   - Te explica qué hace cada archivo
   - Te dice cómo ejecutar el código

### 2. **SEGUNDO: Instalar dependencias** (una sola vez)
   ```bash
   pip install -r requirements.txt
   ```

### 3. **TERCERO: Ver animaciones**
   ```bash
   python main_animacion.py
   ```
   ✨ Genera: `animacion_dijkstra.gif` y `animacion_astar.gif`

### 4. **CUARTO: Ejecutar simulaciones**
   ```bash
   python main_simulaciones_simple.py
   ```
   📊 Genera: 4 gráficos PNG + tabla CSV

### 5. **QUINTO: Analizar resultados**
   - Abre `resultados.csv` en Excel
   - Mira los 4 gráficos PNG
   - Reproduce los 2 GIFs

---

## 📂 Estructura de Archivos

```
Trabajo_final/
│
├─  README.md                   ← LEE ESTO PRIMERO
├─  requirements.txt            ← Dependencias
│
├─  CÓDIGO (5 módulos)
│  ├─ algoritmos.py               (Dijkstra + A*)
│  ├─ animacion.py                (Crear GIFs)
│  ├─ simulaciones.py             (Generar pruebas)
│  ├─ analisis.py                 (Procesar datos)
│  └─ graficas.py                 (Crear gráficos)
│
├─  SCRIPTS (ejecutar estos)
│  ├─ main_animacion.py           → python main_animacion.py
│  └─ main_simulaciones_simple.py → python main_simulaciones_simple.py
│
└─  RESULTADOS (se generan automáticamente)
   ├─ animacion_dijkstra.gif      (2.79 MB)
   ├─ animacion_astar.gif         (0.72 MB)
   ├─ grafico_tiempos.png         (Histograma)
   ├─ grafico_distancias.png      (Boxplot)
   ├─ grafico_promedios.png       (Barras)
   ├─ grafico_simulaciones.png    (Línea)
   └─ resultados.csv              (Tabla de datos)
```

---

## 🎯 ¿Qué hacen los scripts?

### `main_animacion.py`
- Descarga mapa de calles de Laureles
- Ejecuta Dijkstra y captura cada paso
- Ejecuta A* y captura cada paso
- **Genera 2 GIFs animados**

### `main_simulaciones_simple.py`
- Descarga mapa de Laureles
- Crea 10 rutas diferentes
- Ejecuta ambos algoritmos
- **Genera 4 gráficos + tabla CSV**

---

## 📊 Qué Va en Cada Gráfico

| Gráfico | Tipo | Qué Muestra |
|---------|------|-------------|
| grafico_tiempos.png | Histograma | Distribución de tiempos |
| grafico_distancias.png | Boxplot | Distancias por tipo |
| grafico_promedios.png | Barras | Promedios de tiempo y nodos |
| grafico_simulaciones.png | Línea | Rendimiento en cada prueba |

---

## 💡 Resultado Principal

```
A* es 92.5% MÁS RÁPIDO que Dijkstra
A* explora 93.8% MENOS NODOS que Dijkstra
Ambos encuentran la MISMA RUTA ÓPTIMA
```