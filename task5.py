import uuid
import networkx as nx
import matplotlib.pyplot as plt
from collections import deque

class Node:
    def __init__(self, key, color="skyblue"):
        self.left = None
        self.right = None
        self.val = key
        self.color = color
        self.id = str(uuid.uuid4())

def add_edges(graph, node, pos, x=0, y=0, layer=1):
    if node is not None:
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

def draw_tree(tree_root, title="Tree"):
    if not tree_root:
        return
    tree = nx.DiGraph()
    pos = {tree_root.id: (0, 0)}
    tree = add_edges(tree, tree_root, pos)

    colors = [node[1]['color'] for node in tree.nodes(data=True)]
    labels = {node[0]: node[1]['label'] for node in tree.nodes(data=True)}

    plt.figure(figsize=(8, 5))
    plt.title(title)
    nx.draw(tree, pos=pos, labels=labels, arrows=False, node_size=2500, node_color=colors)
    plt.show()

def build_heap_tree(heap_array, index=0):
    if index >= len(heap_array):
        return None
    node = Node(heap_array[index])
    node.left = build_heap_tree(heap_array, 2 * index + 1)
    node.right = build_heap_tree(heap_array, 2 * index + 2)
    return node

# ----------------- РОЗВ'ЯЗОК ЗАВДАННЯ 5 ----------------- #

def generate_color_gradient(n_colors):
    """
    Генерує список з `n_colors` HEX-кольорів від темного до світлого відтінку.
    Базовий колір у форматі RGB (близько до #1296F0).
    """
    colors = []
    # Початковий (темний) відтінок і кінцевий (світлий)
    start_r, start_g, start_b = 10, 50, 100
    end_r, end_g, end_b = 150, 220, 255
    
    for i in range(n_colors):
        # Лінійна інтерполяція для кожного каналу
        ratio = i / max(1, n_colors - 1)
        r = int(start_r + (end_r - start_r) * ratio)
        g = int(start_g + (end_g - start_g) * ratio)
        b = int(start_b + (end_b - start_b) * ratio)
        colors.append(f"#{r:02x}{g:02x}{b:02x}")
    return colors

def dfs_iterative(root):
    """
    Обхід дерева в глибину (DFS) використовуючи СТЕК (без рекурсії).
    """
    if not root:
        return []
        
    visited_nodes = []
    stack = [root]
    
    while stack:
        current = stack.pop()
        visited_nodes.append(current)
        
        # Додаємо правого нащадка першим, щоб лівий оброблявся раніше 
        # (оскільки стек LIFO - Last In First Out)
        if current.right:
            stack.append(current.right)
        if current.left:
            stack.append(current.left)
            
    return visited_nodes

def bfs_iterative(root):
    """
    Обхід дерева в ширину (BFS) використовуючи ЧЕРГУ (без рекурсії).
    """
    if not root:
        return []
        
    visited_nodes = []
    queue = deque([root])
    
    while queue:
        current = queue.popleft()
        visited_nodes.append(current)
        
        # Черга FIFO, тому додаємо зліва направо
        if current.left:
            queue.append(current.left)
        if current.right:
            queue.append(current.right)
            
    return visited_nodes

def visualize_traversal(root, traversal_func, title):
    """
    Виконує обхід, розфарбовує вузли відповідно до порядку відвідування 
    та відображає дерево.
    """
    # Отримуємо порядок обходу вузлів
    visited = traversal_func(root)
    
    # Генеруємо палітру (стільки кольорів, скільки вузлів)
    colors = generate_color_gradient(len(visited))
    
    # Застосовуємо кольори
    for i, node in enumerate(visited):
        node.color = colors[i]
        
    draw_tree(root, title)

if __name__ == "__main__":
    print("--- Завдання 5. Обходи DFS та BFS ---")
    # Створюємо дерево з масиву
    heap_array = [0, 4, 1, 5, 10, 3, 2, 7, 8]
    
    # 1. Візуалізація обходу в глибину (DFS)
    print("Генерую візуалізацію DFS...")
    root_dfs = build_heap_tree(heap_array)
    visualize_traversal(root_dfs, dfs_iterative, "Обхід в глибину (DFS)")
    
    # 2. Візуалізація обходу в ширину (BFS)
    print("Генерую візуалізацію BFS...")
    root_bfs = build_heap_tree(heap_array)
    visualize_traversal(root_bfs, bfs_iterative, "Обхід в ширину (BFS)")
