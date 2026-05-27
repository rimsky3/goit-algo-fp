def greedy_algorithm(items, budget):
    """
    Жадібний алгоритм: вибирає страви, максимізуючи співвідношення 
    калорій до вартості, не перевищуючи заданий бюджет.
    """
    # Рахуємо співвідношення та формуємо список для сортування
    items_ratio = []
    for name, data in items.items():
        ratio = data["calories"] / data["cost"]
        items_ratio.append({
            "name": name, 
            "cost": data["cost"], 
            "calories": data["calories"], 
            "ratio": ratio
        })
    
    # Сортуємо страви за спаданням вигідності (калорій на одиницю вартості)
    items_ratio.sort(key=lambda x: x["ratio"], reverse=True)
    
    chosen_items = []
    total_cost = 0
    total_calories = 0
    
    # Вибираємо страви
    for item in items_ratio:
        if total_cost + item["cost"] <= budget:
            chosen_items.append(item["name"])
            total_cost += item["cost"]
            total_calories += item["calories"]
            
    return chosen_items, total_calories, total_cost

def dynamic_programming(items, budget):
    """
    Динамічне програмування: обчислює оптимальний (найкалорійніший) 
    набір страв не перевищуючи заданий бюджет (Задача про рюкзак 0/1).
    """
    # Перетворюємо словник у список для зручної роботи з індексами
    names = list(items.keys())
    costs = [items[name]["cost"] for name in names]
    calories = [items[name]["calories"] for name in names]
    n = len(names)
    
    # Створюємо DP матрицю розміром (n + 1) x (budget + 1)
    # де dp[i][w] = максимальна калорійність для перших i страв при бюджеті w
    dp = [[0 for _ in range(budget + 1)] for _ in range(n + 1)]
    
    # Заповнюємо таблицю DP
    for i in range(1, n + 1):
        for w in range(1, budget + 1):
            if costs[i-1] <= w:
                # Вибираємо максимум між: "взяти поточну страву" і "не брати її"
                dp[i][w] = max(
                    calories[i-1] + dp[i-1][w - costs[i-1]], 
                    dp[i-1][w]
                )
            else:
                # Страва занадто дорога, не беремо її
                dp[i][w] = dp[i-1][w]
                
    # Зворотний прохід (backtracking) для знаходження складових оптимального набору
    chosen_items = []
    w = budget
    for i in range(n, 0, -1):
        # Якщо калорійність змінилася порівняно з попереднім кроком (без цієї страви),
        # значить ця страва була включена в оптимальний набір
        if dp[i][w] != dp[i-1][w]:
            chosen_items.append(names[i-1])
            w -= costs[i-1] # зменшуємо залишок бюджету
            
    # Результат backtracking йде від кінця до початку, тому обертаємо список (опціонально)
    chosen_items.reverse()
    
    # Фактична вартість (може бути меншою за бюджет)
    total_cost = sum(items[name]["cost"] for name in chosen_items)
    total_calories = dp[n][budget]
    
    return chosen_items, total_calories, total_cost

if __name__ == "__main__":
    items = {
        "pizza": {"cost": 50, "calories": 300},
        "hamburger": {"cost": 40, "calories": 250},
        "hot-dog": {"cost": 30, "calories": 200},
        "pepsi": {"cost": 10, "calories": 100},
        "cola": {"cost": 15, "calories": 220},
        "potato": {"cost": 25, "calories": 350}
    }
    
    BUDGET = 100
    
    print(f"--- Завдання 6. Бюджет: {BUDGET} ---")
    
    print("\n[Жадібний алгоритм]")
    greedy_items, gr_cal, gr_cost = greedy_algorithm(items, BUDGET)
    print(f"Вибрані страви: {greedy_items}")
    print(f"Загальна калорійність: {gr_cal}")
    print(f"Витрачений бюджет:   {gr_cost}")
    
    print("\n[Динамічне програмування]")
    dp_items, dp_cal, dp_cost = dynamic_programming(items, BUDGET)
    print(f"Вибрані страви: {dp_items}")
    print(f"Загальна калорійність: {dp_cal}")
    print(f"Витрачений бюджет:   {dp_cost}")
