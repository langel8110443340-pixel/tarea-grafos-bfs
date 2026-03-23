import streamlit as st
import json
from collections import deque

# --- ALGORITMO BFS DE LA PRESENTACIÓN ---
def encontrar_ruta_bfs(grafo, inicio, objetivo):
    # Usamos una cola que guarda el camino recorrido hasta cada nodo
    cola = deque([[inicio]])
    visitados = set([inicio])

    while cola:
        # Sacamos el primer camino de la cola (nivel actual)
        camino = cola.popleft()
        nodo_actual = camino[-1]

        # Si llegamos al objetivo, devolvemos el camino completo
        if nodo_actual == objetivo:
            return camino

        # Exploramos los "amigos" del nodo actual
        for vecino in grafo.get(nodo_actual, []):
            if vecino not in visitados:
                visitados.add(vecino)
                # Creamos un nuevo camino extendido y lo añadimos a la cola
                nuevo_camino = list(camino)
                nuevo_camino.append(vecino)
                cola.append(nuevo_camino)
                
    return None
# ----------------------------------------

# --- INTERFAZ DE STREAMLIT ---
st.title("Búsqueda en Amplitud (BFS) - Análisis de Grafos")
st.write("Sube tu representación de la red social para encontrar la ruta más corta.")

# Cargar archivo
archivo_cargado = st.file_uploader("Cargar archivo de grafo (.json)", type=["json"])

if archivo_cargado is not None:
    # Leer el JSON
    grafo = json.load(archivo_cargado)
    
    st.write("### Grafo Cargado:")
    st.json(grafo)
    
    # Obtener lista de nodos para los selectores
    nodos = list(grafo.keys())
    
    col1, col2 = st.columns(2)
    with col1:
        inicio = st.selectbox("Nodo de Inicio", nodos)
    with col2:
        objetivo = st.selectbox("Nodo Objetivo", nodos)
        
    if st.button("Buscar Ruta"):
        ruta = encontrar_ruta_bfs(grafo, inicio, objetivo)
        
        if ruta:
            st.success(f"¡Ruta encontrada!: {' ➔ '.join(ruta)}")
        else:
            st.error("No se encontró una conexión entre estos nodos.")