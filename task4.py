import uuid
import networkx as nx
import matplotlib.pyplot as plt

class Node:
    def __init__(self, key, color="skyblue"):
        self.left = None
        self.right = None
        self.val = key
        self.color = color  # Додатковий аргумент для зберігання кольору вузла
        self.id = str(uuid.uuid4())  # Унікальний ідентифікатор для кожного вузла

def add_edges(graph, node, pos, x=0, y=0, layer=1):
    if node is not None:
        # Використання id та збереження значення вузла
        graph.add_node(node.id, color=node.color, label=node.val)
        
        if node.left:
            graph.add_edge(node.id, node.left.id)
            l = x - 1 / 2 ** layer
            pos[node.left.id] = (l, y - 1)
            l = add_edges(graph, node.left, pos, x=l, y=y - 1, layer=layer + 1)
            
        if node.right:
            graph.add_edge(node.id, node.right.id)
            r = x + 1 / 2 ** layer
            pos[node.right.id] = (r, y - 1)
            r = add_edges(graph, node.right, pos, x=r, y=y - 1, layer=layer + 1)
    return graph

def draw_tree(tree_root):
    if not tree_root:
        return
        
    tree = nx.DiGraph()
    pos = {tree_root.id: (0, 0)}
    tree = add_edges(tree, tree_root, pos)

    colors = [node[1]['color'] for node in tree.nodes(data=True)]
    labels = {node[0]: node[1]['label'] for node in tree.nodes(data=True)}  # Значення вузла для міток

    plt.figure(figsize=(8, 5))
    nx.draw(tree, pos=pos, labels=labels, arrows=False, node_size=2500, node_color=colors)
    plt.show()

# ----------------- РОЗВ'ЯЗОК ЗАВДАННЯ 4 ----------------- #

def build_heap_tree(heap_array, index=0):
    """
    Рекурсивно будує структуру бінарного дерева (клас Node) 
    на основі масиву, що представляє бінарну купу, 
    для подальшої візуалізації.
    """
    # Якщо індекс вийшов за межі масиву, вузла не існує
    if index >= len(heap_array):
        return None
        
    # Створюємо поточний вузол
    node = Node(heap_array[index])
    
    # Рекурсивно додаємо лівого та правого нащадків за формулами 2i+1 та 2i+2
    node.left = build_heap_tree(heap_array, 2 * index + 1)
    node.right = build_heap_tree(heap_array, 2 * index + 2)
    
    return node

if __name__ == "__main__":
    print("--- Завдання 4. Візуалізація бінарної купи ---")
    # Масив, який представляє вже сформовану бінарну мін-купу:
    # 0 є коренем, його нащадки 4 і 1, нащадки 4 - це 5 і 10, нащадок 1 - це 3
    heap_array = [0, 4, 1, 5, 10, 3]
    print(f"Масив бінарної купи: {heap_array}")
    
    # 1. Створюємо дерево із купи
    root = build_heap_tree(heap_array)
    
    # 2. Відображаємо дерево
    print("Генерую візуалізацію...")
    draw_tree(root)
