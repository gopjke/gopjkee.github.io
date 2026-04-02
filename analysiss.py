# Исходные данные
expert_data = [
    {'Эксперт 1': [5, 3, 1, 2, 8, 4, 6, 7]},
    {'Эксперт 2': [5, 4, 3, 1, 8, 2, 6, 7]},
    {'Эксперт 3': [1, 7, 5, 4, 8, 2, 3, 6]},
    {'Эксперт 4': [6, 4, 2.5, 2.5, 8, 1, 7, 5]},
    {'Эксперт 5': [8, 2, 4, 6, 3, 5, 1, 7]},
    {'Эксперт 6': [5, 6, 4, 3, 2, 1, 7, 8]},
    {'Эксперт 7': [6, 1, 2, 3, 5, 4, 8, 7]},
    {'Эксперт 8': [5, 1, 3, 2, 7, 4, 6, 8]},
    {'Эксперт 9': [6, 1, 3, 2, 5, 4, 7, 8]},
    {'Эксперт 10': [5, 3, 2, 1, 8, 4, 6, 7]}
]

# Преобразуем данные в удобный формат
projects = list(expert_data[0]['Эксперт 1'].keys())
ranks = [[list(expert.values())[0][i] for expert in expert_data] for i in range(len(projects))]

# Способ 1: Метод средних арифметических рангов
def calculate_mean_ranks(ranks):
    sums = [sum(rank_list) for rank_list in ranks]
    means = [round(s / len(ranks[0]), 2) for s in sums]
    return dict(zip(projects, zip(sums, means)))

mean_ranks = calculate_mean_ranks(ranks)
sorted_mean_ranks = sorted(mean_ranks.items(), key=lambda x: x[1][1])

print("\nСпособ 1: Метод средних арифметических рангов")
print("Проект\tСуммарный ранг\tСредний ранг")
for project, (total, mean) in sorted_mean_ranks:
    print(f"{project}\t{total:.1f}\t\t{mean:.2f}")

# Способ 2: Метод медиан рангов
def calculate_median_ranks(ranks):
    medians = [sorted(rank_list)[len(rank_list)//2] if len(rank_list)%2 else 
              (sorted(rank_list)[len(rank_list)//2 - 1] + sorted(rank_list)[len(rank_list)//2]) / 2 
              for rank_list in ranks]
    return dict(zip(projects, zip([sum(rank_list) for rank_list in ranks], medians)))

median_ranks = calculate_median_ranks(ranks)
sorted_median_ranks = sorted(median_ranks.items(), key=lambda x: x[1][1])

print("\nСпособ 2: Метод медиан рангов")
print("Проект\tСуммарный ранг\tМедианный ранг")
for project, (total, median) in sorted_median_ranks:
    print(f"{project}\t{total:.1f}\t\t{median:.2f}")

# Способ 3: Метод взвешенных средних рангов
weights = [0.12, 0.10, 0.11, 0.13, 0.10, 0.09, 0.12, 0.08, 0.11, 0.04]

def calculate_weighted_ranks(ranks, weights):
    weighted_sums = [sum(rank * weight for rank, weight in zip(rank_list, weights)) for rank_list in ranks]
    weighted_means = [round(ws / sum(weights), 2) for ws in weighted_sums]
    return dict(zip(projects, zip(weighted_sums, weighted_means)))

weighted_ranks = calculate_weighted_ranks(ranks, weights)
sorted_weighted_ranks = sorted(weighted_ranks.items(), key=lambda x: x[1][1])

print("\nСпособ 3: Метод взвешенных средних рангов")
print("Проект\tСуммарный ранг\tВзвешенный средний ранг")
for project, (ws, wm) in sorted_weighted_ranks:
    print(f"{project}\t{ws:.1f}\t\t{wm:.2f}")

# Способ 4: Коэффициент конкордации (согласованности)
def calculate_concordance_coefficient(ranks):
    num_experts = len(ranks[0])
    num_projects = len(ranks)
    
    # Среднее значение суммы рангов
    avg_rank_sum = sum(sum(rank_list) for rank_list in ranks) / num_projects
    
    # Расчёт отклонений и их квадратов
    squared_deviations = [(avg_rank_sum - sum(rank_list)) ** 2 for rank_list in ranks]
    sum_squared_deviations = sum(squared_deviations)
    
    # Поправка на связанные ранги
    def count_ties(rank_list):
        counts = {}
        for rank in rank_list:
            counts[rank] = counts.get(rank, 0) + 1
        return sum(count * (count**2 - 1) // 12 for count in counts.values() if count > 1)
    
    tie_corrections = [count_ties(rank_list) for rank_list in ranks]
    total_tie_correction = sum(tie_corrections)
    
    # Расчёт коэффициента конкордации
    numerator = 12 * sum_squared_deviations
    denominator = num_experts**2 * (num_projects**3 - num_projects) - num_experts * total_tie_correction
    concordance_coefficient = numerator / denominator
    
    return concordance_coefficient

concordance_coeff = calculate_concordance_coefficient(ranks)

print("\nСпособ 4: Коэффициент конкордации")
print(f"Коэффициент конкордации: {concordance_coeff:.4f}")

if concordance_coeff < 0.3:
    agreement_level = "слабая"
elif concordance_coeff < 0.5:
    agreement_level = "умеренная"
else:
    agreement_level = "хорошая"

print(f"Уровень согласованности мнений экспертов: {agreement_level}")