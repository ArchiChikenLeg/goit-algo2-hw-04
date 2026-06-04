import pandas as pd
from collections import deque

# Функція для пошуку збільшуючого шляху (BFS)
def bfs(capacity_matrix, flow_matrix, source, sink, parent):
    visited = [False] * len(capacity_matrix)
    queue = deque([source])
    visited[source] = True

    while queue:
        current_node = queue.popleft()
        
        for neighbor in range(len(capacity_matrix)):
            # Перевірка, чи є залишкова пропускна здатність у каналі
            if not visited[neighbor] and capacity_matrix[current_node][neighbor] - flow_matrix[current_node][neighbor] > 0:
                parent[neighbor] = current_node
                visited[neighbor] = True
                if neighbor == sink:
                    return True
                queue.append(neighbor)
    
    return False

# Основна функція для обчислення максимального потоку
def edmonds_karp(capacity_matrix, source, sink):
    num_nodes = len(capacity_matrix)
    flow_matrix = [[0] * num_nodes for _ in range(num_nodes)]  # Ініціалізуємо матрицю потоку нулем
    parent = [-1] * num_nodes
    max_flow = 0

    # Поки є збільшуючий шлях, додаємо потік
    while bfs(capacity_matrix, flow_matrix, source, sink, parent):
        # Знаходимо мінімальну пропускну здатність уздовж знайденого шляху (вузьке місце)
        path_flow = float('Inf')
        current_node = sink

        while current_node != source:
            previous_node = parent[current_node]
            path_flow = min(path_flow, capacity_matrix[previous_node][current_node] - flow_matrix[previous_node][current_node])
            current_node = previous_node
        
        # Оновлюємо потік уздовж шляху, враховуючи зворотний потік
        current_node = sink
        while current_node != source:
            previous_node = parent[current_node]
            flow_matrix[previous_node][current_node] += path_flow
            flow_matrix[current_node][previous_node] -= path_flow
            current_node = previous_node
        
        # Збільшуємо максимальний потік
        max_flow += path_flow

    return max_flow, flow_matrix

def build_super_graph(capacity_matrix, terminals, stores):
    n = len(capacity_matrix)
    new_n = n + 2

    super_source = n
    super_sink = n + 1

    new_graph = [[0] * new_n for _ in range(new_n)]

    # копіюємо старий граф
    for i in range(n):
        for j in range(n):
            new_graph[i][j] = capacity_matrix[i][j]

    # super_source → terminals
    for t in terminals:
        new_graph[super_source][t] = float('inf')

    # stores → super_sink
    for s in stores:
        new_graph[s][super_sink] = float('inf')

    return new_graph, super_source, super_sink


# Матриця пропускної здатності для каналів у мережі (capacity_matrix)
capacity_matrix = [
    [0,0,25,20,15,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0], #Т1 -> С1, С2, С3
    [0,0,0,10,15,30,0,0,0,0,0,0,0,0,0,0,0,0,0,0], #T2 -> C2, C3, C4
    [0,0,0,0,0,0,15,10,20,0,0,0,0,0,0,0,0,0,0,0], #C1 -> M1, M2, M3
    [0,0,0,0,0,0,0,0,0,15,10,25,0,0,0,0,0,0,0,0], #C2 -> M4, M5, M6
    [0,0,0,0,0,0,0,0,0,0,0,0,20,15,10,0,0,0,0,0], #C3 -> M7, M8, M9
    [0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,20,10,15,5,10]  #C4 -> M10, M11, M12, M13, M14
]

#source = 0  
#sink = 6    



flows = []

graph, source, sink = build_super_graph(
    capacity_matrix,
    terminals=[0, 1],
    stores=list(range(6, 20))
)

max_flow, flow_matrix = edmonds_karp(graph, source, sink)

for i in range(2):          # термінали
    for j in range(6, 20):  # магазини
        if flow_matrix[i][j] > 0:
            flows.append((
                f"Термінал {i+1}",
                f"Магазин {j-5}",
                flow_matrix[i][j]
            ))
            
df = pd.DataFrame(flows, columns=[
    "Термінал",
    "Магазин",
    "Фактичний Потік (одиниць)"
])

print(df)
#print(f"Максимальний потік: {edmonds_karp(capacity_matrix, source, sink)}")
