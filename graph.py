
import networkx as nx
import matplotlib.pyplot as plt

# Створюємо граф
G = nx.DiGraph()

# Додаємо ребра з пропускною здатністю
edges = [
    (0,2,25), #Т1 -> С1
    (0,3,20), #T1 -> C2
    (0,4,15), #T1 -> C3
    (1,4,15), #T2 -> C3
    (1,5,30), #T2 -> C4
    (1,3,10), #T2 -> C2
    (2,6,15), #C1 -> M1
    (2,7,10), #C1 -> M2
    (2,8,20), #C1 -> M3
    (3,9,15), #C2 -> M4
    (3,10,10), #C2 -> M5
    (3,11,25), #C2 -> M6
    (4,12,20), #C3 -> M7
    (4,13,15), #C3 -> M8
    (4,14,10), #C3 -> M9
    (5,15,20), #C4 -> M10
    (5,16,10), #C4 -> M11
    (5,17,15), #C4 -> M12
    (5,18,5),   #C4 -> M13
    (5,19,10)  #C4 -> M14
]

# Додаємо всі ребра до графа
G.add_weighted_edges_from(edges)

# Позиції для малювання графа
pos = {
    0: (1, 2),  # T1
    1: (5, 2),  # T2
    2: (2, 3),  # C1
    3: (4, 3),  # C2
    4: (2, 1),  # C3
    5: (4, 1),  # C4
    6: (0, 4),  # M1
    7: (1, 4),  # M2
    8: (2, 4),  # M3
    9: (3, 4),  # M4
    10: (4, 4), # M5
    11: (5, 4), # M6        
    12: (0, 0), # M7
    13: (1,0), # M8
    14: (2,0), # M9
    15: (3,0), # M10
    16: (4,0), # M11
    17: (5,0), # M12
    18: (6,0), # M13
    19: (7,0)  # M14
}

# Малюємо граф
plt.figure(figsize=(10, 6))
nx.draw(G, pos, with_labels=True, node_size=2000, node_color="skyblue", font_size=12, font_weight="bold", arrows=True)
labels = nx.get_edge_attributes(G, 'weight')
nx.draw_networkx_edge_labels(G, pos, edge_labels=labels)

# Відображаємо граф
plt.savefig("graph.png")
plt.show()
