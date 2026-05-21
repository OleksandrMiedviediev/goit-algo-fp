from __future__ import annotations

import random
from collections import Counter


def monte_carlo_two_dice(trials: int) -> dict[int, int]:
	if trials <= 0:
		raise ValueError("trials must be a positive integer")

	counts: Counter[int] = Counter()
	for _ in range(trials):
		total = random.randint(1, 6) + random.randint(1, 6)
		counts[total] += 1

	return {total: counts.get(total, 0) for total in range(2, 13)}


def analytical_probabilities() -> dict[int, float]:
	favorable = {
		2: 1,
		3: 2,
		4: 3,
		5: 4,
		6: 5,
		7: 6,
		8: 5,
		9: 4,
		10: 3,
		11: 2,
		12: 1,
	}
	return {total: favorable[total] / 36 for total in range(2, 13)}


def build_results(trials: int) -> list[dict[str, float]]:
	counts = monte_carlo_two_dice(trials)
	analytical = analytical_probabilities()

	rows: list[dict[str, float]] = []
	for total in range(2, 13):
		empirical_prob = counts[total] / trials
		analytic_prob = analytical[total]
		rows.append(
			{
				"sum": float(total),
				"count": float(counts[total]),
				"empirical_prob": empirical_prob,
				"analytic_prob": analytic_prob,
				"abs_error": abs(empirical_prob - analytic_prob),
			}
		)
	return rows


def print_table(rows: list[dict[str, float]], trials: int) -> None:
	print(f"Trials: {trials}")
	print(
		f"{'Sum':>3} | {'Count':>8} | {'Monte Carlo':>12} | {'Analytical':>10} | {'Abs Error':>9}"
	)
	print("-" * 58)
	for row in rows:
		print(
			f"{int(row['sum']):>3} | "
			f"{int(row['count']):>8} | "
			f"{row['empirical_prob'] * 100:>10.2f}% | "
			f"{row['analytic_prob'] * 100:>8.2f}% | "
			f"{row['abs_error'] * 100:>7.3f}%"
		)

	mean_abs_error = sum(row["abs_error"] for row in rows) / len(rows)
	max_error = max(rows, key=lambda r: r["abs_error"])
	print("\nComparison summary:")
	print(f"Mean absolute error: {mean_abs_error * 100:.4f}%")
	print(
		"Max absolute error: "
		f"{max_error['abs_error'] * 100:.4f}% at sum {int(max_error['sum'])}"
	)


def show_probability_chart(rows: list[dict[str, float]]) -> bool:
	try:
		import matplotlib.pyplot as plt
	except ImportError:
		return False

	sums = [int(row["sum"]) for row in rows]
	empirical = [row["empirical_prob"] * 100 for row in rows]
	analytical = [row["analytic_prob"] * 100 for row in rows]

	plt.figure(figsize=(10, 6))
	plt.plot(sums, empirical, marker="o", linewidth=2, label="Monte Carlo")
	plt.plot(sums, analytical, marker="s", linestyle="--", label="Analytical")
	plt.title("Two Dice Sum Probabilities")
	plt.xlabel("Sum")
	plt.ylabel("Probability, %")
	plt.xticks(sums)
	plt.grid(alpha=0.3)
	plt.legend()
	plt.tight_layout()
	plt.show()
	plt.close()
	return True


def main() -> None:
	trials = 1_000_000
	rows = build_results(trials)
	print_table(rows, trials)

	if show_probability_chart(rows):
		print("\nГрафік успішно відображено.")
	else:
		print("\nMatplotlib не встановлено, графік не побудовано.")


if __name__ == "__main__":
	main()
