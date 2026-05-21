from __future__ import annotations

from typing import Dict, List, Tuple


ItemData = Dict[str, Dict[str, int]]


items: ItemData = {
	"pizza": {"cost": 50, "calories": 300},
	"hamburger": {"cost": 40, "calories": 250},
	"hot-dog": {"cost": 30, "calories": 200},
	"pepsi": {"cost": 10, "calories": 100},
	"cola": {"cost": 15, "calories": 220},
	"potato": {"cost": 25, "calories": 350},
}


def greedy_algorithm(data: ItemData, budget: int) -> tuple[list[str], int, int]:
	if budget < 0:
		raise ValueError("Бюджет не може бути від'ємним.")

	sorted_items = sorted(
		data.items(),
		key=lambda item: item[1]["calories"] / item[1]["cost"],
		reverse=True,
	)

	selected: list[str] = []
	total_cost = 0
	total_calories = 0

	for name, info in sorted_items:
		item_cost = info["cost"]
		item_calories = info["calories"]
		if total_cost + item_cost <= budget:
			selected.append(name)
			total_cost += item_cost
			total_calories += item_calories

	return selected, total_cost, total_calories


def dynamic_programming(data: ItemData, budget: int) -> tuple[list[str], int, int]:
	if budget < 0:
		raise ValueError("Бюджет не може бути від'ємним.")

	names: list[str] = list(data.keys())
	n = len(names)

	dp = [[0 for _ in range(budget + 1)] for _ in range(n + 1)]

	for i in range(1, n + 1):
		item = data[names[i - 1]]
		cost = item["cost"]
		calories = item["calories"]
		for current_budget in range(budget + 1):
			dp[i][current_budget] = dp[i - 1][current_budget]
			if cost <= current_budget:
				with_item = dp[i - 1][current_budget - cost] + calories
				if with_item > dp[i][current_budget]:
					dp[i][current_budget] = with_item

	selected: list[str] = []
	current_budget = budget
	for i in range(n, 0, -1):
		if dp[i][current_budget] != dp[i - 1][current_budget]:
			name = names[i - 1]
			selected.append(name)
			current_budget -= data[name]["cost"]

	selected.reverse()
	total_cost = sum(data[name]["cost"] for name in selected)
	total_calories = dp[n][budget]

	return selected, total_cost, total_calories


def main() -> None:
	budget = 100

	greedy_selection, greedy_cost, greedy_calories = greedy_algorithm(items, budget)
	dp_selection, dp_cost, dp_calories = dynamic_programming(items, budget)

	print(f"Бюджет: {budget}")
	print("\nЖадібний алгоритм:")
	print(f"Обрані страви: {greedy_selection}")
	print(f"Загальна вартість: {greedy_cost}")
	print(f"Загальна калорійність: {greedy_calories}")

	print("\nДинамічне програмування:")
	print(f"Обрані страви: {dp_selection}")
	print(f"Загальна вартість: {dp_cost}")
	print(f"Загальна калорійність: {dp_calories}")


if __name__ == "__main__":
	main()
