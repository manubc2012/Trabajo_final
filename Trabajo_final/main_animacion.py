"""
Script principal para generar animaciones de Dijkstra y A*
Usa datos reales de calles del barrio Laureles, Medellín
"""

import osmnx as ox
import networkx as nx
from algoritmos import dijkstra, astar
from animacion import GraphAnimator
import time


def main():
    """Genera animaciones de los algoritmos."""
    
    print("=" * 70)
    print("ANIMACIÓN DE ALGORITMOS: Dijkstra vs A*")
    print("Ubicación: Laureles, Medellín, Colombia")
    print("=" * 70)
    
    # Paso 1: Obtener grafo de Laureles
    print("\n[1/5] Descargando grafo de calles...")
    try:
        G = ox.graph_from_place(
            "Laureles, Medellin, Colombia",
            network_type="drive"
        )
        print(f"  ✓ Grafo cargado: {len(G.nodes())} nodos, {len(G.edges())} aristas")
    except Exception as e:
        print(f"  ✗ Error descargando grafo: {e}")
        print("  Asegúrate de tener conexión a internet y osmnx instalado")
        return
    
    # Paso 2: Seleccionar origen y destino
    # Coordenadas dentro de Laureles (lat, lon)
    origen = (6.2442, -75.5940)
    destino = (6.2525, -75.5830)
    
    print("\n[2/5] Encontrando nodos más cercanos...")
    nodo_origen = ox.distance.nearest_nodes(G, origen[1], origen[0])
    nodo_destino = ox.distance.nearest_nodes(G, destino[1], destino[0])
    print(f"  ✓ Origen: nodo {nodo_origen}")
    print(f"  ✓ Destino: nodo {nodo_destino}")
    
    # Paso 3: Ejecutar Dijkstra
    print("\n[3/5] Ejecutando Dijkstra...")
    start_time = time.perf_counter()
    resultado_dijkstra = dijkstra(G, nodo_origen, nodo_destino)
    tiempo_dijkstra = time.perf_counter() - start_time
    resultado_dijkstra['time'] = tiempo_dijkstra
    
    print(f"  ✓ Tiempo: {tiempo_dijkstra:.4f} segundos")
    print(f"  ✓ Nodos explorados: {resultado_dijkstra['nodes_explored']}")
    print(f"  ✓ Distancia: {resultado_dijkstra['distance']/1000:.3f} km")
    print(f"  ✓ Pasos capturados: {len(resultado_dijkstra['history'])}")
    
    # Paso 4: Ejecutar A*
    print("\n[4/5] Ejecutando A*...")
    
    # Crear diccionario de posiciones
    pos = {node: (G.nodes[node]['y'], G.nodes[node]['x']) for node in G.nodes()}
    
    start_time = time.perf_counter()
    resultado_astar = astar(G, nodo_origen, nodo_destino, pos=pos)
    tiempo_astar = time.perf_counter() - start_time
    resultado_astar['time'] = tiempo_astar
    
    print(f"  ✓ Tiempo: {tiempo_astar:.4f} segundos")
    print(f"  ✓ Nodos explorados: {resultado_astar['nodes_explored']}")
    print(f"  ✓ Distancia: {resultado_astar['distance']/1000:.3f} km")
    print(f"  ✓ Pasos capturados: {len(resultado_astar['history'])}")
    
    # Paso 5: Generar animaciones
    print("\n[5/5] Generando GIFs...")
    print("  (Este proceso toma algunos minutos...)")
    
    # Dijkstra
    print("\n  Generando animación de Dijkstra...")
    animator_dijkstra = GraphAnimator(
        G,
        resultado_dijkstra,
        "Dijkstra",
        output_path='animacion_dijkstra.gif',
        figsize=(10, 8)
    )
    animator_dijkstra.generate_frames(sample_rate=10)
    animator_dijkstra.save_gif(duration=100)
    
    # A*
    print("\n  Generando animación de A*...")
    animator_astar = GraphAnimator(
        G,
        resultado_astar,
        "A*",
        output_path='animacion_astar.gif',
        figsize=(10, 8)
    )
    animator_astar.generate_frames(sample_rate=5)
    animator_astar.save_gif(duration=100)
    
    # Resumen final
    print("\n" + "=" * 70)
    print("RESUMEN DE RESULTADOS")
    print("=" * 70)
    print(f"\nDijkstra:")
    print(f"  Tiempo:          {tiempo_dijkstra:.6f} segundos")
    print(f"  Nodos explorados: {resultado_dijkstra['nodes_explored']}")
    print(f"  Distancia:       {resultado_dijkstra['distance']/1000:.3f} km")
    
    print(f"\nA*:")
    print(f"  Tiempo:          {tiempo_astar:.6f} segundos")
    print(f"  Nodos explorados: {resultado_astar['nodes_explored']}")
    print(f"  Distancia:       {resultado_astar['distance']/1000:.3f} km")
    
    print(f"\nComparación:")
    mejora_tiempo = ((tiempo_dijkstra - tiempo_astar) / tiempo_dijkstra) * 100
    mejora_nodos = ((resultado_dijkstra['nodes_explored'] - resultado_astar['nodes_explored']) / resultado_dijkstra['nodes_explored']) * 100
    print(f"  A* es {mejora_tiempo:.1f}% más rápido que Dijkstra")
    print(f"  A* exploró {mejora_nodos:.1f}% menos nodos que Dijkstra")
    
    if resultado_dijkstra['distance'] == resultado_astar['distance']:
        print(f"  ✓ Ambos algoritmos encontraron la ruta óptima (misma distancia)")
    
    print("\n✓ ¡Animaciones generadas exitosamente!")
    print("=" * 70)


if __name__ == "__main__":
    main()

