from collections import deque


def busca_em_largura(grafo, inicio, objetivo):
    # Fila para armazenar os caminhos
    fila = deque([[inicio]])
    
    # Conjunto para marcar nós visitados
    visitados = set()
    
    while fila:
        # Remove o primeiro caminho da fila
        caminho = fila.popleft()
        no = caminho[-1]
        
        # Se encontrou o objetivo
        if no == objetivo:
            return caminho
        
        # Se ainda não visitado
        if no not in visitados:
            visitados.add(no)
            
            # Adiciona vizinhos na fila
            for vizinho in grafo[no]:
                novo_caminho = list(caminho)
                novo_caminho.append(vizinho)
                fila.append(novo_caminho)
    
    return None  # Se não encontrar caminho

grafo = {
    'A': ['B', 'C'],
    'B': ['D', 'E'],
    'C': ['F'],
    'D': [],
    'E': ['F'],
    'F': []
}

resultado = busca_em_largura(grafo, 'A', 'F')

print("Caminho encontrado:", resultado)