import random
import time
import numpy as np
import matplotlib.pyplot as plt


def insertion_sort_with_metrics(arr):
    a = arr.copy()
    comparisons = 0
    shifts = 0

    start_time = time.perf_counter()

    for i in range(1, len(a)):
        key = a[i]
        j = i - 1

        while j >= 0:
            comparisons += 1
            if a[j] > key:
                a[j + 1] = a[j]
                shifts += 1
                j -= 1
            else:
                break

        a[j + 1] = key

    end_time = time.perf_counter()
    elapsed_time = end_time - start_time
    return a, comparisons, shifts, elapsed_time


def generate_inputs(n, case_type):
    if case_type == "sorted":
        return list(range(n))
    elif case_type == "reverse":
        return list(range(n, 0, -1))
    elif case_type == "random":
        return [random.randint(0, n * 10) for _ in range(n)]
    else:
        raise ValueError("Unknown case type")


def run_experiment(sizes, trials=3):
    cases = ["sorted", "reverse", "random"]
    results = {
        case: {"times": [], "comparisons": [], "shifts": []}
        for case in cases
    }

    for n in sizes:
        for case in cases:
            total_time = 0.0
            total_comp = 0
            total_shifts = 0

            for _ in range(trials):
                data = generate_inputs(n, case)
                _, comp, shf, t = insertion_sort_with_metrics(data)
                total_time += t
                total_comp += comp
                total_shifts += shf

            results[case]["times"].append(total_time / trials)
            results[case]["comparisons"].append(total_comp // trials)
            results[case]["shifts"].append(total_shifts // trials)

    return results


def plot_analysis(sizes, results):
    n_arr = np.array(sizes, dtype=float)

    sorted_times = np.array(results["sorted"]["times"])
    random_times = np.array(results["random"]["times"])
    reverse_times = np.array(results["reverse"]["times"])

    max_rev_time = max(reverse_times[-1], 1e-9)
    o_n_curve = (n_arr / n_arr[-1]) * max_rev_time
    o_n2_curve = ((n_arr ** 2) / (n_arr[-1] ** 2)) * max_rev_time

    plt.figure(figsize=(10, 6))

    plt.plot(sizes, sorted_times, marker="o", label="Insertion Sort - Sorted (Best Case)")
    plt.plot(sizes, random_times, marker="s", label="Insertion Sort - Random (Average Case)")
    plt.plot(sizes, reverse_times, marker="^", label="Insertion Sort - Reverse Sorted (Worst Case)")

    plt.plot(sizes, o_n_curve, linestyle="--", label="Reference O(n) [Linear]")
    plt.plot(sizes, o_n2_curve, linestyle=":", linewidth=2, label="Reference O(n^2) [Quadratic]")

    plt.title("Empirical Analysis of Insertion Sort vs O(n) and O(n^2)")
    plt.xlabel("Input Size (n)")
    plt.ylabel("Running Time (seconds)")
    plt.grid(True, linestyle="--", alpha=0.5)
    plt.legend()
    plt.tight_layout()

    plt.savefig("insertion_sort_analysis.png", dpi=300)
    plt.show()


if __name__ == "__main__":
    random.seed(42)

    sizes = list(range(100, 5001, 200))
    if sizes[-1] != 5000:
        sizes.append(5000)

    experiment_results = run_experiment(sizes, trials=3)

    print(f"{'n':>6} | {'Sorted (s)':>12} | {'Random (s)':>12} | {'Reverse (s)':>12} | {'Rev Shifts':>12}")
    print("-" * 66)
    for idx, n in enumerate(sizes):
        s_t = experiment_results["sorted"]["times"][idx]
        r_t = experiment_results["random"]["times"][idx]
        rv_t = experiment_results["reverse"]["times"][idx]
        rv_sh = experiment_results["reverse"]["shifts"][idx]
        print(f"{n:>6} | {s_t:>12.6f} | {r_t:>12.6f} | {rv_t:>12.6f} | {rv_sh:>12}")

    plot_analysis(sizes, experiment_results)
