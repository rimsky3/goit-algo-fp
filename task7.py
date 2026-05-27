import random
import matplotlib.pyplot as plt

def simulate_dice_rolls(num_trials):
    """
    Симулює кидки двох кубиків і підраховує кількість випадінь кожної суми.
    """
    sums_count = {i: 0 for i in range(2, 13)}
    
    for _ in range(num_trials):
        dice1 = random.randint(1, 6)
        dice2 = random.randint(1, 6)
        sums_count[dice1 + dice2] += 1
        
    # Обчислюємо ймовірності у відсотках
    probabilities = {k: (v / num_trials) * 100 for k, v in sums_count.items()}
    return probabilities

def main():
    num_trials = 1_000_000
    print(f"--- Завдання 7. Метод Монте-Карло ---")
    print(f"Симуляція {num_trials} кидків...")
    
    # Виконуємо симуляцію
    mc_probs = simulate_dice_rolls(num_trials)
    
    # Аналітичні (теоретичні) ймовірності
    analytical_probs = {
        2: 2.78, 3: 5.56, 4: 8.33, 5: 11.11, 6: 13.89, 7: 16.67,
        8: 13.89, 9: 11.11, 10: 8.33, 11: 5.56, 12: 2.78
    }
    
    # Вивід результатів у вигляді таблиці
    print("\nСума\tМонте-Карло\tАналітична (Теорія)")
    print("-" * 50)
    for i in range(2, 13):
        print(f"{i}\t{mc_probs[i]:.2f}%\t\t{analytical_probs[i]:.2f}%")
        
    print("\nГенерую графік... (Закрийте вікно графіка для завершення роботи)")
        
    # Підготовка даних для графіка
    sums = list(range(2, 13))
    mc_values = [mc_probs[s] for s in sums]
    analytical_values = [analytical_probs[s] for s in sums]
    
    # Побудова графіка
    plt.figure(figsize=(10, 6))
    bar_width = 0.4
    index = list(range(len(sums)))
    
    # Побудова подвійних стовпчиків
    plt.bar([i - bar_width/2 for i in index], mc_values, bar_width, label=f'Монте-Карло ({num_trials} кидків)', color='skyblue')
    plt.bar([i + bar_width/2 for i in index], analytical_values, bar_width, label='Аналітична (Теорія)', color='salmon')
    
    plt.xlabel('Сума чисел на двох кубиках', fontsize=12)
    plt.ylabel('Ймовірність (%)', fontsize=12)
    plt.title('Ймовірності сум при киданні двох кубиків (Монте-Карло vs Аналітика)', fontsize=14)
    plt.xticks(index, sums)
    plt.legend()
    plt.grid(axis='y', linestyle='--', alpha=0.7)
    
    plt.show()

if __name__ == '__main__':
    main()
