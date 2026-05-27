import heapq

def dijkstra(graph, start):
    """
    Реалізація алгоритму Дейкстри для знаходження найкоротших шляхів
    у зваженому графі з використанням бінарної купи (піраміди).
    
    :param graph: словник суміжності графа, де ключі - вершини, 
                  а значення - словники сусідів та їхніх ваг.
    :param start: початкова вершина, від якої рахуються відстані.
    :return: словник мінімальних відстаней від стартової вершини до всіх інших.
    """
    
    # Ініціалізуємо відстані до всіх вершин як нескінченність
    distances = {vertex: float('infinity') for vertex in graph}
    # Відстань від початкової вершини до самої себе дорівнює 0
    distances[start] = 0
    
    # Використовуємо бінарну купу (priority queue) для оптимізації вибору вершини.
    # Елементи в купі зберігаються як кортежі: (відстань, поточна_вершина)
    priority_queue = [(0, start)]
    
    while priority_queue:
        # Отримуємо вершину з найменшою поточною відстанню (O(log V))
        current_distance, current_vertex = heapq.heappop(priority_queue)
        
        # Якщо ми витягли зістарілий запис (відстань більша, ніж вже знайдена),
        # то ігноруємо цей витяг
        if current_distance > distances[current_vertex]:
            continue
            
        # Перевіряємо всіх сусідів поточної вершини
        for neighbor, weight in graph[current_vertex].items():
            distance = current_distance + weight
            
            # Якщо знайдений шлях коротший, ніж існуючий для цього сусіда
            if distance < distances[neighbor]:
                distances[neighbor] = distance
                # Додаємо оновлений запис у бінарну купу (O(log V))
                heapq.heappush(priority_queue, (distance, neighbor))
                
    return distances

def print_graph(graph):
    for node, edges in graph.items():
        print(f"  {node} -> {edges}")

if __name__ == "__main__":
    # Створення графа у вигляді словника суміжності
    print("--- Завдання 3. Алгоритм Дейкстри з бінарною купою ---")
    graph = {
        'A': {'B': 5, 'C': 2},
        'B': {'A': 5, 'C': 1, 'D': 3},
        'C': {'A': 2, 'B': 1, 'D': 8, 'E': 4},
        'D': {'B': 3, 'C': 8, 'E': 2, 'F': 6},
        'E': {'C': 4, 'D': 2, 'F': 3},
        'F': {'D': 6, 'E': 3}
    }
    
    print("\nСтруктура створеного зваженого графа:")
    print_graph(graph)
    
    start_node = 'A'
    print(f"\nЗнаходження найкоротших шляхів від вершини '{start_node}':")
    
    # Виклик функції пошуку
    shortest_paths = dijkstra(graph, start_node)
    
    # Вивід результатів
    print("\nРезультати (найкоротші відстані):")
    for vertex, distance in shortest_paths.items():
        print(f"Відстань {start_node} -> {vertex}: {distance}")