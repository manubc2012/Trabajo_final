"""
Módulo de gráficos: Crea visualizaciones de resultados
"""

import matplotlib.pyplot as plt
import pandas as pd
import numpy as np


class ResultsVisualizer:
    """Crea gráficos comparativos de los resultados."""
    
    def __init__(self, df):
        """
        Args:
            df: DataFrame de pandas con resultados
        """
        self.df = df
        self.colors = {'Dijkstra': '#e74c3c', 'A*': '#27ae60'}
    
    def plot_time_histogram(self, filename='grafico_tiempos.png'):
        """Crea histograma comparativo de tiempos."""
        
        fig, ax = plt.subplots(figsize=(12, 6))
        
        dijkstra_times = self.df[self.df['algoritmo'] == 'Dijkstra']['tiempo']
        astar_times = self.df[self.df['algoritmo'] == 'A*']['tiempo']
        
        bins = np.linspace(0, max(dijkstra_times.max(), astar_times.max()), 15)
        
        ax.hist(dijkstra_times, bins=bins, alpha=0.7, label='Dijkstra', 
                color=self.colors['Dijkstra'], edgecolor='black')
        ax.hist(astar_times, bins=bins, alpha=0.7, label='A*', 
                color=self.colors['A*'], edgecolor='black')
        
        ax.set_xlabel('Tiempo de ejecución (segundos)', fontsize=12, fontweight='bold')
        ax.set_ylabel('Frecuencia', fontsize=12, fontweight='bold')
        ax.set_title('Distribución de Tiempos de Ejecución\nDijkstra vs A*', 
                    fontsize=14, fontweight='bold', pad=20)
        ax.legend(fontsize=11, loc='upper right')
        ax.grid(True, alpha=0.3)
        
        plt.tight_layout()
        plt.savefig(filename, dpi=300, bbox_inches='tight')
        print(f"✓ Gráfico guardado: {filename}")
        plt.close()
    
    def plot_distance_boxplot(self, filename='grafico_distancias.png'):
        """Crea boxplot de distancias por tipo de ruta."""
        
        fig, ax = plt.subplots(figsize=(12, 6))
        
        data_to_plot = []
        labels = []
        colors_list = []
        
        for route_type in ['corta', 'media', 'larga']:
            for algo in ['Dijkstra', 'A*']:
                dist = self.df[(self.df['tipo'] == route_type) & 
                              (self.df['algoritmo'] == algo)]['distancia']
                if len(dist) > 0:
                    data_to_plot.append(dist / 1000)  # Convertir a km
                    labels.append(f"{route_type}\n{algo}")
                    colors_list.append(self.colors[algo])
        
        bp = ax.boxplot(data_to_plot, labels=labels, patch_artist=True)
        
        for patch, color in zip(bp['boxes'], colors_list):
            patch.set_facecolor(color)
            patch.set_alpha(0.7)
        
        ax.set_ylabel('Distancia (km)', fontsize=12, fontweight='bold')
        ax.set_xlabel('Tipo de Ruta y Algoritmo', fontsize=12, fontweight='bold')
        ax.set_title('Distribución de Distancias por Tipo de Ruta', 
                    fontsize=14, fontweight='bold', pad=20)
        ax.grid(True, alpha=0.3, axis='y')
        
        plt.tight_layout()
        plt.savefig(filename, dpi=300, bbox_inches='tight')
        print(f"✓ Gráfico guardado: {filename}")
        plt.close()
    
    def plot_average_comparison(self, filename='grafico_promedios.png'):
        """Crea gráfico de barras con promedios de tiempo y nodos."""
        
        fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 6))
        
        # Promedios
        dijkstra_time = self.df[self.df['algoritmo'] == 'Dijkstra']['tiempo'].mean()
        astar_time = self.df[self.df['algoritmo'] == 'A*']['tiempo'].mean()
        
        dijkstra_nodes = self.df[self.df['algoritmo'] == 'Dijkstra']['nodos_explorados'].mean()
        astar_nodes = self.df[self.df['algoritmo'] == 'A*']['nodos_explorados'].mean()
        
        # Gráfico 1: Tiempo
        x_pos = [0, 1]
        times = [dijkstra_time, astar_time]
        colors = [self.colors['Dijkstra'], self.colors['A*']]
        
        ax1.bar(x_pos, times, color=colors, alpha=0.7, edgecolor='black', linewidth=2)
        ax1.set_ylabel('Tiempo promedio (segundos)', fontsize=11, fontweight='bold')
        ax1.set_title('Tiempo de Ejecución Promedio', fontsize=12, fontweight='bold')
        ax1.set_xticks(x_pos)
        ax1.set_xticklabels(['Dijkstra', 'A*'])
        ax1.grid(True, alpha=0.3, axis='y')
        
        # Añadir valores en barras
        for i, (x, time) in enumerate(zip(x_pos, times)):
            ax1.text(x, time + max(times)*0.02, f'{time:.6f}s', 
                    ha='center', va='bottom', fontweight='bold')
        
        # Gráfico 2: Nodos
        nodes = [dijkstra_nodes, astar_nodes]
        
        ax2.bar(x_pos, nodes, color=colors, alpha=0.7, edgecolor='black', linewidth=2)
        ax2.set_ylabel('Nodos explorados (promedio)', fontsize=11, fontweight='bold')
        ax2.set_title('Cantidad de Nodos Explorados', fontsize=12, fontweight='bold')
        ax2.set_xticks(x_pos)
        ax2.set_xticklabels(['Dijkstra', 'A*'])
        ax2.grid(True, alpha=0.3, axis='y')
        
        # Añadir valores en barras
        for i, (x, node) in enumerate(zip(x_pos, nodes)):
            ax2.text(x, node + max(nodes)*0.02, f'{node:.0f}', 
                    ha='center', va='bottom', fontweight='bold')
        
        plt.suptitle('Comparación de Promedios', fontsize=14, fontweight='bold', y=1.02)
        plt.tight_layout()
        plt.savefig(filename, dpi=300, bbox_inches='tight')
        print(f"✓ Gráfico guardado: {filename}")
        plt.close()
    
    def plot_performance_by_simulation(self, filename='grafico_simulaciones.png'):
        """Crea gráfico de línea mostrando rendimiento por simulación."""
        
        fig, ax = plt.subplots(figsize=(14, 6))
        
        simulations = sorted(self.df['simulacion'].unique())
        
        dijkstra_times = []
        astar_times = []
        
        for sim in simulations:
            d_time = self.df[(self.df['simulacion'] == sim) & 
                            (self.df['algoritmo'] == 'Dijkstra')]['tiempo'].values
            a_time = self.df[(self.df['simulacion'] == sim) & 
                            (self.df['algoritmo'] == 'A*')]['tiempo'].values
            
            if len(d_time) > 0:
                dijkstra_times.append(d_time[0])
            if len(a_time) > 0:
                astar_times.append(a_time[0])
        
        x_pos = range(len(simulations))
        
        ax.plot(x_pos, dijkstra_times, marker='o', linewidth=2.5, markersize=8,
               label='Dijkstra', color=self.colors['Dijkstra'])
        ax.plot(x_pos, astar_times, marker='s', linewidth=2.5, markersize=8,
               label='A*', color=self.colors['A*'])
        
        ax.set_xlabel('Número de Simulación', fontsize=12, fontweight='bold')
        ax.set_ylabel('Tiempo de ejecución (segundos)', fontsize=12, fontweight='bold')
        ax.set_title('Rendimiento por Simulación', fontsize=14, fontweight='bold', pad=20)
        ax.set_xticks(x_pos)
        ax.set_xticklabels([f'Sim {s}' for s in simulations])
        ax.legend(fontsize=11, loc='upper left')
        ax.grid(True, alpha=0.3)
        
        plt.tight_layout()
        plt.savefig(filename, dpi=300, bbox_inches='tight')
        print(f"✓ Gráfico guardado: {filename}")
        plt.close()
    
    def generate_all_graphs(self):
        """Genera todos los gráficos."""
        
        print("\n" + "=" * 70)
        print("GENERANDO GRÁFICOS")
        print("=" * 70 + "\n")
        
        self.plot_time_histogram()
        self.plot_distance_boxplot()
        self.plot_average_comparison()
        self.plot_performance_by_simulation()
        
        print("\n✓ ¡Todos los gráficos generados exitosamente!")
