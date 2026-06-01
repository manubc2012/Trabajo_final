"""
Script principal para ejecutar todas las simulaciones - VERSIÓN SIMPLIFICADA
Usa coordenadas predefinidas para generar rutas
"""

import osmnx as ox
import numpy as np
from simulaciones import SimulationGenerator
from analisis import ResultsAnalyzer
from graficas import ResultsVisualizer


def main():
    """Ejecuta todo el pipeline de simulaciones y análisis."""
    
    print("\n" + "=" * 70)
    print("SIMULACIONES: DIJKSTRA vs A*")
    print("=" * 70)
    print("\nEsta ejecución generará:")
    print("  • 10 pares origen-destino (3 cortos, 4 medios, 3 largos)")
    print("  • Ejecución de Dijkstra y A* en cada par")
    print("  • Análisis estadístico completo")
    print("  • 4 gráficos comparativos")
    
    # Paso 1: Obtener el grafo
    print("\n[1/5] Descargando grafo de Laureles...")
    try:
        G = ox.graph_from_place(
            "Laureles, Medellin, Colombia",
            network_type="drive"
        )
        print(f"  ✓ Grafo cargado: {len(G.nodes())} nodos, {len(G.edges())} aristas")
    except Exception as e:
        print(f"  ✗ Error: {e}")
        return
    
    # Crear diccionario de posiciones
    pos = {node: (G.nodes[node]['y'], G.nodes[node]['x']) for node in G.nodes()}
    
    # Paso 2: Generar pares origen-destino usando coordenadas predefinidas
    print("\n[2/5] Generando pares origen-destino...")
    
    # Coordenadas dentro de Laureles (lat, lon)
    # Estas están distribuidas en toda la zona
    coordinate_pairs = [
        # Cortas (3)
        ((6.2442, -75.5940), (6.2460, -75.5920), "corta"),
        ((6.2470, -75.5910), (6.2485, -75.5895), "corta"),
        ((6.2490, -75.5880), (6.2505, -75.5870), "corta"),
        # Medias (4)
        ((6.2420, -75.5960), (6.2500, -75.5850), "media"),
        ((6.2450, -75.5920), (6.2520, -75.5880), "media"),
        ((6.2480, -75.5900), (6.2540, -75.5830), "media"),
        ((6.2430, -75.5940), (6.2530, -75.5870), "media"),
        # Largas (3)
        ((6.2400, -75.6000), (6.2550, -75.5800), "larga"),
        ((6.2380, -75.6020), (6.2560, -75.5780), "larga"),
        ((6.2410, -75.5980), (6.2570, -75.5820), "larga"),
    ]
    
    pairs = []
    for i, (origen_coord, destino_coord, tipo) in enumerate(coordinate_pairs, 1):
        try:
            nodo_origen = ox.distance.nearest_nodes(G, origen_coord[1], origen_coord[0])
            nodo_destino = ox.distance.nearest_nodes(G, destino_coord[1], destino_coord[0])
            
            pairs.append({
                'id': i,
                'origen': nodo_origen,
                'destino': nodo_destino,
                'tipo': tipo,
                'distancia_esperada': 0
            })
            
            print(f"  ✓ Ruta {i} ({tipo}): {nodo_origen} -> {nodo_destino}")
        except Exception as e:
            print(f"  ✗ Ruta {i}: Error - {str(e)[:50]}")
    
    print(f"\n✓ Total de pares generados: {len(pairs)}/10")
    
    # Paso 3: Ejecutar simulaciones
    print("\n[3/5] Ejecutando simulaciones...")
    generator = SimulationGenerator(G, pos)
    results = generator.run_simulations(pairs)
    
    if len(results) == 0:
        print("\n⚠️ No se generaron resultados. Verifica la conectividad del grafo.")
        return
    
    # Paso 4: Analizar resultados
    print("\n[4/5] Analizando resultados...")
    analyzer = ResultsAnalyzer(results)
    analyzer.print_full_table()
    analyzer.get_summary_stats()
    analyzer.get_stats_by_type()
    analyzer.save_to_csv('resultados.csv')
    
    # Paso 5: Generar gráficos (solo si hay datos)
    if len(analyzer.get_dataframe()) > 0:
        print("\n[5/5] Generando gráficos...")
        visualizer = ResultsVisualizer(analyzer.get_dataframe())
        visualizer.generate_all_graphs()
    else:
        print("\n⚠️ No hay datos suficientes para generar gráficos")
    
    # Resumen final
    print("\n" + "=" * 70)
    print("✓ ¡SIMULACIONES COMPLETADAS!")
    print("=" * 70)
    print("\nArchivos generados:")
    print("  • resultados.csv - Tabla completa de resultados")
    if len(analyzer.get_dataframe()) > 0:
        print("  • grafico_tiempos.png - Histograma de tiempos de ejecución")
        print("  • grafico_distancias.png - Boxplot de distancias")
        print("  • grafico_promedios.png - Barras con promedios")
        print("  • grafico_simulaciones.png - Línea de rendimiento por simulación")
    print("\nPróximo paso: Revisar los gráficos y crear el informe PDF")
    print("=" * 70 + "\n")


if __name__ == "__main__":
    main()
