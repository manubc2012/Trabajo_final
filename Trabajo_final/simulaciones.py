"""
Módulo de simulaciones: Genera múltiples rutas origen-destino
para comparar el rendimiento de Dijkstra vs A*
"""

import osmnx as ox
import random
import time
from algoritmos import dijkstra, astar


class SimulationGenerator:
    """Genera y ejecuta simulaciones en múltiples rutas."""
    
    def __init__(self, graph, pos=None):
        """
        Args:
            graph: Grafo NetworkX de OSMnx
            pos: Diccionario de posiciones (lat, lon)
        """
        self.graph = graph
        self.nodes = list(graph.nodes())
        
        if pos is None:
            self.pos = {node: (graph.nodes[node]['y'], graph.nodes[node]['x']) 
                       for node in graph.nodes()}
        else:
            self.pos = pos
    
    def _get_distance_between_nodes(self, node1, node2):
        """Calcula distancia en metros entre dos nodos."""
        try:
            # Usar la función de NetworkX para shortest path
            path = ox.shortest_path(self.graph, node1, node2, weight='length')
            distance = 0
            for i in range(len(path) - 1):
                try:
                    edge_data = self.graph.get_edge_data(path[i], path[i+1])
                    if edge_data:
                        # Si es un multigraph, tomar el primer edge
                        if isinstance(edge_data, dict):
                            distance += edge_data.get('length', 1)
                        else:
                            # MultiDiGraph - dict of dicts
                            first_edge = edge_data.get(0, {})
                            distance += first_edge.get('length', 1)
                except:
                    distance += 1
            return max(distance, 100)
        except:
            return None
    
    def _find_route_pair(self, min_distance, max_distance, max_attempts=100):
        """
        Encuentra un par de nodos con distancia dentro del rango.
        
        Args:
            min_distance: Distancia mínima en metros
            max_distance: Distancia máxima en metros
            max_attempts: Número máximo de intentos
        
        Returns:
            (node1, node2, distance) o None si no encuentra
        """
        for _ in range(max_attempts):
            node1 = random.choice(self.nodes)
            node2 = random.choice(self.nodes)
            
            if node1 == node2:
                continue
            
            dist = self._get_distance_between_nodes(node1, node2)
            
            if dist is None:
                continue
            
            if min_distance <= dist <= max_distance:
                return (node1, node2, dist)
        
        return None
    
    def generate_simulation_pairs(self, num_short=3, num_medium=4, num_long=3):
        """
        Genera pares origen-destino de diferentes longitudes.
        
        Args:
            num_short: Cantidad de rutas cortas (300-500m)
            num_medium: Cantidad de rutas medias (800-1500m)
            num_long: Cantidad de rutas largas (2000m+)
        
        Returns:
            Lista de tuplas (origen, destino, tipo, distancia_esperada)
        """
        pairs = []
        
        print("\n" + "=" * 70)
        print("GENERANDO PARES ORIGEN-DESTINO")
        print("=" * 70)
        
        # Rutas cortas
        print("\n🟦 Generando rutas cortas (300-500m)...")
        short_count = 0
        for i in range(num_short):
            result = self._find_route_pair(300, 500, max_attempts=150)
            if result:
                node1, node2, dist = result
                pairs.append({
                    'id': len(pairs) + 1,
                    'origen': node1,
                    'destino': node2,
                    'tipo': 'corta',
                    'distancia_esperada': dist
                })
                short_count += 1
                print(f"  ✓ Ruta {short_count}: {dist/1000:.2f} km")
        
        # Rutas medias
        print("\n🟩 Generando rutas medias (800-1500m)...")
        medium_count = 0
        for i in range(num_medium):
            result = self._find_route_pair(800, 1500, max_attempts=150)
            if result:
                node1, node2, dist = result
                pairs.append({
                    'id': len(pairs) + 1,
                    'origen': node1,
                    'destino': node2,
                    'tipo': 'media',
                    'distancia_esperada': dist
                })
                medium_count += 1
                print(f"  ✓ Ruta {medium_count}: {dist/1000:.2f} km")
        
        # Rutas largas
        print("\n🟥 Generando rutas largas (2000m+)...")
        long_count = 0
        for i in range(num_long):
            result = self._find_route_pair(2000, 10000, max_attempts=150)
            if result:
                node1, node2, dist = result
                pairs.append({
                    'id': len(pairs) + 1,
                    'origen': node1,
                    'destino': node2,
                    'tipo': 'larga',
                    'distancia_esperada': dist
                })
                long_count += 1
                print(f"  ✓ Ruta {long_count}: {dist/1000:.2f} km")
        
        total_expected = num_short + num_medium + num_long
        print(f"\n✓ Total de pares generados: {len(pairs)}/{total_expected}")
        return pairs
    
    def run_simulations(self, pairs):
        """
        Ejecuta Dijkstra y A* en cada par origen-destino.
        
        Args:
            pairs: Lista de pares origen-destino
        
        Returns:
            Lista de resultados con métricas
        """
        results = []
        
        print("\n" + "=" * 70)
        print("EJECUTANDO SIMULACIONES")
        print("=" * 70)
        
        for pair in pairs:
            sim_id = pair['id']
            origen = pair['origen']
            destino = pair['destino']
            tipo = pair['tipo']
            
            print(f"\n[Simulación {sim_id}] Ruta {tipo}")
            print(f"  Origen → Destino")
            
            # Ejecutar Dijkstra
            print(f"  ↳ Ejecutando Dijkstra...", end=" ", flush=True)
            start = time.perf_counter()
            resultado_dijkstra = dijkstra(self.graph, origen, destino)
            tiempo_dijkstra = time.perf_counter() - start
            print(f"✓ ({tiempo_dijkstra:.4f}s, {resultado_dijkstra['nodes_explored']} nodos)")
            
            results.append({
                'simulacion': sim_id,
                'tipo': tipo,
                'algoritmo': 'Dijkstra',
                'tiempo': tiempo_dijkstra,
                'nodos_explorados': resultado_dijkstra['nodes_explored'],
                'distancia': resultado_dijkstra['distance'],
                'path_length': len(resultado_dijkstra['path'])
            })
            
            # Ejecutar A*
            print(f"  ↳ Ejecutando A*...", end=" ", flush=True)
            start = time.perf_counter()
            resultado_astar = astar(self.graph, origen, destino, pos=self.pos)
            tiempo_astar = time.perf_counter() - start
            print(f"✓ ({tiempo_astar:.4f}s, {resultado_astar['nodes_explored']} nodos)")
            
            results.append({
                'simulacion': sim_id,
                'tipo': tipo,
                'algoritmo': 'A*',
                'tiempo': tiempo_astar,
                'nodos_explorados': resultado_astar['nodes_explored'],
                'distancia': resultado_astar['distance'],
                'path_length': len(resultado_astar['path'])
            })
            
            # Comparación
            mejora_tiempo = ((tiempo_dijkstra - tiempo_astar) / tiempo_dijkstra) * 100
            mejora_nodos = ((resultado_dijkstra['nodes_explored'] - resultado_astar['nodes_explored']) 
                           / resultado_dijkstra['nodes_explored']) * 100
            
            print(f"\n  Mejora A*: {mejora_tiempo:.1f}% más rápido, {mejora_nodos:.1f}% menos nodos")
        
        return results
