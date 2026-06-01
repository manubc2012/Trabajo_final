"""
Módulo de análisis: Procesa resultados y genera estadísticas
"""

import pandas as pd
import numpy as np


class ResultsAnalyzer:
    """Analiza resultados de simulaciones."""
    
    def __init__(self, results_list):
        """
        Args:
            results_list: Lista de diccionarios con resultados
        """
        self.df = pd.DataFrame(results_list)
    
    def get_summary_stats(self):
        """Calcula estadísticas resumidas por algoritmo."""
        
        print("\n" + "=" * 70)
        print("ESTADÍSTICAS RESUMIDAS")
        print("=" * 70)
        
        if len(self.df) == 0:
            print("⚠️ No hay resultados para analizar")
            return {}
        
        stats = {}
        
        for algo in ['Dijkstra', 'A*']:
            data = self.df[self.df['algoritmo'] == algo]
            
            if len(data) == 0:
                continue
            
            stats[algo] = {
                'tiempo_promedio': data['tiempo'].mean(),
                'tiempo_std': data['tiempo'].std(),
                'tiempo_min': data['tiempo'].min(),
                'tiempo_max': data['tiempo'].max(),
                
                'nodos_promedio': data['nodos_explorados'].mean(),
                'nodos_std': data['nodos_explorados'].std(),
                'nodos_min': data['nodos_explorados'].min(),
                'nodos_max': data['nodos_explorados'].max(),
                
                'distancia_promedio': data['distancia'].mean(),
            }
        
        # Imprimir
        if 'Dijkstra' in stats:
            print("\n📊 DIJKSTRA:")
            print(f"  Tiempo:        {stats['Dijkstra']['tiempo_promedio']:.6f} ± {stats['Dijkstra']['tiempo_std']:.6f} s")
            print(f"  Nodos:         {stats['Dijkstra']['nodos_promedio']:.0f} ± {stats['Dijkstra']['nodos_std']:.0f}")
            print(f"  Distancia prom: {stats['Dijkstra']['distancia_promedio']/1000:.3f} km")
        
        if 'A*' in stats:
            print("\n📊 A*:")
            print(f"  Tiempo:        {stats['A*']['tiempo_promedio']:.6f} ± {stats['A*']['tiempo_std']:.6f} s")
            print(f"  Nodos:         {stats['A*']['nodos_promedio']:.0f} ± {stats['A*']['nodos_std']:.0f}")
            print(f"  Distancia prom: {stats['A*']['distancia_promedio']/1000:.3f} km")
        
        if 'Dijkstra' in stats and 'A*' in stats:
            mejora_tiempo = ((stats['Dijkstra']['tiempo_promedio'] - stats['A*']['tiempo_promedio']) 
                            / stats['Dijkstra']['tiempo_promedio']) * 100
            mejora_nodos = ((stats['Dijkstra']['nodos_promedio'] - stats['A*']['nodos_promedio']) 
                           / stats['Dijkstra']['nodos_promedio']) * 100
            
            print(f"\n⚡ A* mejora:")
            print(f"  Velocidad: {mejora_tiempo:.1f}% más rápido")
            print(f"  Eficiencia: {mejora_nodos:.1f}% menos nodos")
        
        return stats
    
    def get_stats_by_type(self):
        """Estadísticas separadas por tipo de ruta."""
        
        print("\n" + "=" * 70)
        print("ESTADÍSTICAS POR TIPO DE RUTA")
        print("=" * 70)
        
        stats_by_type = {}
        
        for route_type in ['corta', 'media', 'larga']:
            print(f"\n🔹 Rutas {route_type}:")
            
            for algo in ['Dijkstra', 'A*']:
                data = self.df[(self.df['tipo'] == route_type) & (self.df['algoritmo'] == algo)]
                
                if len(data) > 0:
                    tiempo_prom = data['tiempo'].mean()
                    nodos_prom = data['nodos_explorados'].mean()
                    
                    print(f"  {algo}: {tiempo_prom:.6f}s, {nodos_prom:.0f} nodos")
                    
                    key = f"{route_type}_{algo}"
                    stats_by_type[key] = {
                        'tiempo': tiempo_prom,
                        'nodos': nodos_prom,
                        'count': len(data)
                    }
        
        return stats_by_type
    
    def save_to_csv(self, filename='resultados.csv'):
        """Guarda resultados en CSV."""
        
        # Redondear valores
        df_save = self.df.copy()
        df_save['tiempo'] = df_save['tiempo'].round(6)
        df_save['distancia'] = df_save['distancia'].round(0)
        
        df_save.to_csv(filename, index=False)
        print(f"\n✓ Resultados guardados en: {filename}")
        print(f"  Total de registros: {len(df_save)}")
    
    def print_full_table(self):
        """Imprime tabla completa de resultados."""
        
        print("\n" + "=" * 70)
        print("TABLA COMPLETA DE RESULTADOS")
        print("=" * 70 + "\n")
        
        if len(self.df) == 0:
            print("⚠️ No hay resultados que mostrar (lista vacía)")
            return
        
        # Crear copia con columnas formateadas
        df_display = self.df.copy()
        df_display['tiempo'] = df_display['tiempo'].apply(lambda x: f"{x:.6f}")
        df_display['distancia'] = df_display['distancia'].apply(lambda x: f"{x/1000:.3f}km")
        df_display['nodos_explorados'] = df_display['nodos_explorados'].astype(int)
        
        # Renombrar columnas
        df_display = df_display.rename(columns={
            'simulacion': 'Sim',
            'tipo': 'Tipo',
            'algoritmo': 'Algoritmo',
            'tiempo': 'Tiempo (s)',
            'nodos_explorados': 'Nodos',
            'distancia': 'Distancia',
            'path_length': 'Pasos'
        })
        
        print(df_display[['Sim', 'Tipo', 'Algoritmo', 'Tiempo (s)', 'Nodos', 'Distancia']].to_string(index=False))
    
    def get_dataframe(self):
        """Retorna el DataFrame de pandas."""
        return self.df
