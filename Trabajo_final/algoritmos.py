"""
Implementación de algoritmos de búsqueda: Dijkstra y A*
"""

import heapq
import math
from collections import defaultdict


def haversine_distance(coord1, coord2):
    """Calcula distancia haversine entre dos coordenadas (lat, lon)."""
    lat1, lon1 = coord1
    lat2, lon2 = coord2
    
    R = 6371000  # Radio de la Tierra en metros
    
    phi1 = math.radians(lat1)
    phi2 = math.radians(lat2)
    delta_phi = math.radians(lat2 - lat1)
    delta_lambda = math.radians(lon2 - lon1)
    
    a = math.sin(delta_phi / 2) ** 2 + math.cos(phi1) * math.cos(phi2) * math.sin(delta_lambda / 2) ** 2
    c = 2 * math.atan2(math.sqrt(a), math.sqrt(1 - a))
    
    return R * c


def dijkstra(graph, start, end, pos=None):
    """
    Algoritmo de Dijkstra con tracking de exploración.
    
    Args:
        graph: Grafo de NetworkX
        start: Nodo inicial
        end: Nodo final
        pos: Diccionario de posiciones (coordenadas)
    
    Returns:
        {
            'path': lista de nodos en la ruta final,
            'distance': distancia total en metros,
            'explored': lista de nodos explorados (en orden),
            'history': lista de frames con estado en cada iteración,
            'time_info': información de tiempo de ejecución
        }
    """
    
    distances = {node: float('inf') for node in graph.nodes()}
    distances[start] = 0
    
    parents = {start: None}
    pq = [(0, start)]  # (distancia, nodo)
    
    explored = []
    frontier = set()
    history = []
    
    while pq:
        current_dist, current = heapq.heappop(pq)
        
        if current == end:
            break
        
        if current in explored:
            continue
        
        explored.append(current)
        frontier.discard(current)
        
        # Capturar estado
        history.append({
            'explored': explored.copy(),
            'frontier': frontier.copy(),
            'current': current,
            'distances': distances.copy()
        })
        
        for neighbor in graph.neighbors(current):
            edge_data = graph.get_edge_data(current, neighbor, default={})
            weight = edge_data.get('length', 1)
            
            if weight is None:
                weight = 1
            
            distance = current_dist + weight
            
            if distance < distances[neighbor]:
                distances[neighbor] = distance
                parents[neighbor] = current
                heapq.heappush(pq, (distance, neighbor))
                frontier.add(neighbor)
    
    # Reconstruir ruta
    path = []
    current = end
    while current is not None:
        path.append(current)
        current = parents.get(current)
    path.reverse()
    
    # Calcular distancia total
    total_distance = 0
    for i in range(len(path) - 1):
        edge_data = graph.get_edge_data(path[i], path[i+1], default={})
        total_distance += edge_data.get('length', 0)
    
    return {
        'path': path,
        'distance': total_distance,
        'explored': explored,
        'history': history,
        'nodes_explored': len(explored)
    }


def astar(graph, start, end, pos=None):
    """
    Algoritmo A* con tracking de exploración.
    
    Args:
        graph: Grafo de NetworkX
        start: Nodo inicial
        end: Nodo final
        pos: Diccionario de posiciones (latitud, longitud)
    
    Returns:
        {
            'path': lista de nodos en la ruta final,
            'distance': distancia total en metros,
            'explored': lista de nodos explorados (en orden),
            'history': lista de frames con estado en cada iteración,
            'time_info': información de tiempo de ejecución
        }
    """
    
    if pos is None:
        pos = {node: (graph.nodes[node]['y'], graph.nodes[node]['x']) for node in graph.nodes()}
    
    def heuristic(node):
        """Heurística: distancia haversine hacia el destino."""
        if node not in pos or end not in pos:
            return 0
        return haversine_distance(pos[node], pos[end])
    
    g_score = {node: float('inf') for node in graph.nodes()}
    g_score[start] = 0
    
    f_score = {node: float('inf') for node in graph.nodes()}
    f_score[start] = heuristic(start)
    
    parents = {start: None}
    pq = [(f_score[start], start)]  # (f_score, nodo)
    
    explored = []
    frontier = set()
    history = []
    in_open = {start}
    
    while pq:
        _, current = heapq.heappop(pq)
        
        if current not in in_open:
            continue
        
        if current == end:
            in_open.remove(current)
            break
        
        in_open.remove(current)
        explored.append(current)
        frontier.discard(current)
        
        # Capturar estado
        history.append({
            'explored': explored.copy(),
            'frontier': frontier.copy(),
            'current': current,
            'g_score': g_score.copy()
        })
        
        for neighbor in graph.neighbors(current):
            if neighbor in explored:
                continue
            
            edge_data = graph.get_edge_data(current, neighbor, default={})
            weight = edge_data.get('length', 1)
            
            if weight is None:
                weight = 1
            
            tentative_g = g_score[current] + weight
            
            if tentative_g < g_score[neighbor]:
                parents[neighbor] = current
                g_score[neighbor] = tentative_g
                f_score[neighbor] = g_score[neighbor] + heuristic(neighbor)
                
                if neighbor not in in_open:
                    heapq.heappush(pq, (f_score[neighbor], neighbor))
                    in_open.add(neighbor)
                    frontier.add(neighbor)
    
    # Reconstruir ruta
    path = []
    current = end
    while current is not None:
        path.append(current)
        current = parents.get(current)
    path.reverse()
    
    # Calcular distancia total
    total_distance = 0
    for i in range(len(path) - 1):
        edge_data = graph.get_edge_data(path[i], path[i+1], default={})
        total_distance += edge_data.get('length', 0)
    
    return {
        'path': path,
        'distance': total_distance,
        'explored': explored,
        'history': history,
        'nodes_explored': len(explored)
    }
