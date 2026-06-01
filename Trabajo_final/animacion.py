"""
Módulo de animación para visualizar algoritmos de búsqueda
"""

import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.patches import FancyBboxPatch
import networkx as nx
import numpy as np
from PIL import Image
import io
import os


class GraphAnimator:
    """Crea animaciones GIF de algoritmos de búsqueda en grafos."""
    
    def __init__(self, graph, algo_results, algorithm_name, output_path='animacion.gif', figsize=(14, 10)):
        """
        Args:
            graph: Grafo NetworkX
            algo_results: Diccionario retornado por dijkstra() o astar()
            algorithm_name: Nombre del algoritmo (ej: 'Dijkstra', 'A*')
            output_path: Ruta del archivo GIF a generar
            figsize: Tamaño de la figura
        """
        self.graph = graph
        self.algo_results = algo_results
        self.algorithm_name = algorithm_name
        self.output_path = output_path
        self.figsize = figsize
        
        # Extraer información
        self.path = algo_results['path']
        self.explored = algo_results['explored']
        self.history = algo_results['history']
        self.distance = algo_results['distance']
        self.nodes_explored = algo_results['nodes_explored']
        
        # Posiciones de nodos
        self.pos = {node: (graph.nodes[node]['x'], graph.nodes[node]['y']) for node in graph.nodes()}
        
        self.frames = []
    
    def generate_frames(self, sample_rate=1):
        """
        Genera frames para cada paso del algoritmo.
        
        Args:
            sample_rate: Muestreo de frames (1=cada paso, 10=cada 10 pasos)
        """
        
        # Colores
        color_street = '#cccccc'      # Gris para calles
        color_explored = '#3498db'    # Azul para nodos explorados
        color_frontier = '#e74c3c'    # Rojo para frontera
        color_path = '#27ae60'        # Verde para ruta final
        color_start = '#f39c12'       # Naranja para inicio
        color_end = '#9b59b6'         # Púrpura para destino
        
        # Frame inicial (solo grafo)
        frame = self._create_base_frame(
            title=f"{self.algorithm_name}: Inicio",
            info_text=f"Nodos explorados: 0 / {len(self.explored)}"
        )
        self.frames.append(frame)
        
        # Frames por cada paso de exploración (muestreado)
        history_sampled = self.history[::sample_rate]
        for step_idx, state in enumerate(history_sampled):
            explored_so_far = state['explored']
            frontier = state['frontier']
            current_node = state['current']
            actual_step = step_idx * sample_rate + 1
            
            fig, ax = plt.subplots(figsize=self.figsize, facecolor='white')
            
            # Dibujar todas las aristas
            for u, v in self.graph.edges():
                x = [self.pos[u][0], self.pos[v][0]]
                y = [self.pos[u][1], self.pos[v][1]]
                ax.plot(x, y, color=color_street, linewidth=0.8, alpha=0.7)
            
            # Dibujar nodos explorados
            if explored_so_far:
                nx.draw_networkx_nodes(
                    self.graph,
                    self.pos,
                    nodelist=explored_so_far,
                    node_color=color_explored,
                    node_size=40,
                    ax=ax
                )
            
            # Dibujar frontera
            if frontier:
                nx.draw_networkx_nodes(
                    self.graph,
                    self.pos,
                    nodelist=list(frontier),
                    node_color=color_frontier,
                    node_size=50,
                    ax=ax
                )
            
            # Dibujar nodo actual
            if current_node in self.graph:
                nx.draw_networkx_nodes(
                    self.graph,
                    self.pos,
                    nodelist=[current_node],
                    node_color='#f1c40f',
                    node_size=80,
                    ax=ax,
                    edgecolors='black',
                    linewidths=2
                )
            
            # Dibujar inicio y destino
            if self.path:
                nx.draw_networkx_nodes(
                    self.graph,
                    self.pos,
                    nodelist=[self.path[0]],
                    node_color=color_start,
                    node_size=120,
                    ax=ax,
                    edgecolors='black',
                    linewidths=2.5
                )
                
                nx.draw_networkx_nodes(
                    self.graph,
                    self.pos,
                    nodelist=[self.path[-1]],
                    node_color=color_end,
                    node_size=120,
                    ax=ax,
                    edgecolors='black',
                    linewidths=2.5
                )
            
            # Configurar ejes
            ax.set_title(
                f"{self.algorithm_name}: Exploración (Paso {actual_step}/{len(self.history)})",
                fontsize=16,
                fontweight='bold',
                pad=20
            )
            ax.axis('off')
            
            # Panel de información
            info_text = (
                f"Nodos explorados: {len(explored_so_far)}\n"
                f"Nodos en frontera: {len(frontier)}\n"
                f"Nodo actual: {current_node}"
            )
            
            # Leyenda
            legend_elements = [
                mpatches.Patch(facecolor=color_street, edgecolor='black', label='Calles'),
                mpatches.Patch(facecolor=color_explored, edgecolor='black', label='Explorados'),
                mpatches.Patch(facecolor=color_frontier, edgecolor='black', label='Frontera'),
                mpatches.Patch(facecolor='#f1c40f', edgecolor='black', label='Actual'),
                mpatches.Patch(facecolor=color_start, edgecolor='black', label='Inicio'),
                mpatches.Patch(facecolor=color_end, edgecolor='black', label='Destino'),
            ]
            
            ax.legend(
                handles=legend_elements,
                loc='upper left',
                fontsize=10,
                framealpha=0.95
            )
            
            # Texto de información
            ax.text(
                0.98, 0.05,
                info_text,
                transform=ax.transAxes,
                fontsize=11,
                verticalalignment='bottom',
                horizontalalignment='right',
                bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.8),
                family='monospace'
            )
            
            frame = self._fig_to_image(fig)
            self.frames.append(frame)
            plt.close(fig)
        
        # Frame final (ruta completa)
        frame = self._create_final_frame(color_start, color_end, color_path, color_street)
        self.frames.append(frame)
    
    def _create_base_frame(self, title, info_text):
        """Crea frame base del grafo sin exploración."""
        fig, ax = plt.subplots(figsize=self.figsize, facecolor='white')
        
        # Dibujar aristas
        for u, v in self.graph.edges():
            x = [self.pos[u][0], self.pos[v][0]]
            y = [self.pos[u][1], self.pos[v][1]]
            ax.plot(x, y, color='#cccccc', linewidth=0.8, alpha=0.7)
        
        # Dibujar todos los nodos en gris claro
        nx.draw_networkx_nodes(
            self.graph,
            self.pos,
            node_color='#e8e8e8',
            node_size=30,
            ax=ax
        )
        
        # Dibujar inicio y destino
        if self.path:
            nx.draw_networkx_nodes(
                self.graph,
                self.pos,
                nodelist=[self.path[0]],
                node_color='#f39c12',
                node_size=120,
                ax=ax,
                edgecolors='black',
                linewidths=2.5
            )
            
            nx.draw_networkx_nodes(
                self.graph,
                self.pos,
                nodelist=[self.path[-1]],
                node_color='#9b59b6',
                node_size=120,
                ax=ax,
                edgecolors='black',
                linewidths=2.5
            )
        
        ax.set_title(title, fontsize=16, fontweight='bold', pad=20)
        ax.axis('off')
        
        legend_elements = [
            mpatches.Patch(facecolor='#cccccc', edgecolor='black', label='Calles'),
            mpatches.Patch(facecolor='#f39c12', edgecolor='black', label='Inicio'),
            mpatches.Patch(facecolor='#9b59b6', edgecolor='black', label='Destino'),
        ]
        
        ax.legend(handles=legend_elements, loc='upper left', fontsize=10, framealpha=0.95)
        
        ax.text(
            0.98, 0.05,
            info_text,
            transform=ax.transAxes,
            fontsize=11,
            verticalalignment='bottom',
            horizontalalignment='right',
            bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.8),
            family='monospace'
        )
        
        frame = self._fig_to_image(fig)
        plt.close(fig)
        return frame
    
    def _create_final_frame(self, color_start, color_end, color_path, color_street):
        """Crea frame final mostrando la ruta completa."""
        fig, ax = plt.subplots(figsize=self.figsize, facecolor='white')
        
        # Dibujar aristas
        for u, v in self.graph.edges():
            x = [self.pos[u][0], self.pos[v][0]]
            y = [self.pos[u][1], self.pos[v][1]]
            ax.plot(x, y, color=color_street, linewidth=0.8, alpha=0.7)
        
        # Dibujar todos los nodos explorados
        if self.explored:
            nx.draw_networkx_nodes(
                self.graph,
                self.pos,
                nodelist=self.explored,
                node_color='#3498db',
                node_size=40,
                ax=ax
            )
        
        # Dibujar ruta en verde
        if len(self.path) > 1:
            path_edges = [(self.path[i], self.path[i+1]) for i in range(len(self.path) - 1)]
            for u, v in path_edges:
                x = [self.pos[u][0], self.pos[v][0]]
                y = [self.pos[u][1], self.pos[v][1]]
                ax.plot(x, y, color=color_path, linewidth=3)
        
        # Dibujar nodos de la ruta
        if self.path:
            nx.draw_networkx_nodes(
                self.graph,
                self.pos,
                nodelist=self.path,
                node_color=color_path,
                node_size=60,
                ax=ax
            )
            
            # Inicio y destino
            nx.draw_networkx_nodes(
                self.graph,
                self.pos,
                nodelist=[self.path[0]],
                node_color=color_start,
                node_size=120,
                ax=ax,
                edgecolors='black',
                linewidths=2.5
            )
            
            nx.draw_networkx_nodes(
                self.graph,
                self.pos,
                nodelist=[self.path[-1]],
                node_color=color_end,
                node_size=120,
                ax=ax,
                edgecolors='black',
                linewidths=2.5
            )
        
        ax.set_title(
            f"{self.algorithm_name}: Ruta Encontrada",
            fontsize=16,
            fontweight='bold',
            pad=20
        )
        ax.axis('off')
        
        # Leyenda
        legend_elements = [
            mpatches.Patch(facecolor=color_street, edgecolor='black', label='Calles'),
            mpatches.Patch(facecolor='#3498db', edgecolor='black', label='Explorados'),
            mpatches.Patch(facecolor=color_path, edgecolor='black', label='Ruta Final'),
            mpatches.Patch(facecolor=color_start, edgecolor='black', label='Inicio'),
            mpatches.Patch(facecolor=color_end, edgecolor='black', label='Destino'),
        ]
        
        ax.legend(handles=legend_elements, loc='upper left', fontsize=10, framealpha=0.95)
        
        # Información final
        info_text = (
            f"Nodos explorados: {self.nodes_explored}\n"
            f"Distancia: {self.distance/1000:.3f} km\n"
            f"Completado ✓"
        )
        
        ax.text(
            0.98, 0.05,
            info_text,
            transform=ax.transAxes,
            fontsize=11,
            verticalalignment='bottom',
            horizontalalignment='right',
            bbox=dict(boxstyle='round', facecolor='lightgreen', alpha=0.8),
            family='monospace'
        )
        
        frame = self._fig_to_image(fig)
        plt.close(fig)
        return frame
    
    def _fig_to_image(self, fig):
        """Convierte figura matplotlib a imagen PIL."""
        buf = io.BytesIO()
        fig.savefig(buf, format='png', dpi=100, bbox_inches='tight', facecolor='white')
        buf.seek(0)
        image = Image.open(buf)
        return image.copy()
    
    def save_gif(self, duration=200, loop=0):
        """
        Guarda los frames como GIF.
        
        Args:
            duration: Duración de cada frame en milisegundos
            loop: Número de loops (0 = infinito)
        """
        if not self.frames:
            self.generate_frames()
        
        self.frames[0].save(
            self.output_path,
            save_all=True,
            append_images=self.frames[1:],
            duration=duration,
            loop=loop,
            optimize=False
        )
        
        print(f"✓ GIF guardado en: {self.output_path}")
        print(f"  Frames: {len(self.frames)}")
        print(f"  Duración por frame: {duration} ms")
        print(f"  Tamaño: {os.path.getsize(self.output_path) / 1024 / 1024:.2f} MB")
