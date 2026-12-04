import platform
import random
import statistics
import time


def selection_sort(arr):
  """Sorts a list in ascending order using Selection Sort (O(n^2) complexity)."""
  n = len(arr)
  for i in range(n):
    min_idx = i
    for j in range(i + 1, n):
      if arr[j] < arr[min_idx]:
        min_idx = j
    arr[i], arr[min_idx] = arr[min_idx], arr[i]
  return arr


def generate_dataset(size, seed=42):
  """Generates a reproducible list of random integers."""
  rng = random.Random(seed)
  return [rng.randint(1, 1_000_000) for _ in range(size)]


def measure_workload(label, size, repeats=3):
  """Runs the sorting task multiple times and records execution times."""
  base_data = generate_dataset(size)
  run_times = []

  for run in range(1, repeats + 1):
    # Copy the unsorted list so every repeat gets the exact same workload
    data_copy = base_data.copy()

    start_time = time.perf_counter()
    selection_sort(data_copy)
    end_time = time.perf_counter()

    elapsed = end_time - start_time
    run_times.append(elapsed)
    print(f"  [{label}] Run {run}/{repeats} (n = {size:,}): {elapsed:.6f} s")

  avg_time = statistics.mean(run_times)
  return run_times, avg_time


def main():
  print("=" * 65)
  print("COMPUTING SYSTEMS INVESTIGATION: WORKLOAD VS. PERFORMANCE")
  print("=" * 65)
  print(f"Environment : Local ({platform.system()} {platform.release()})")
  print(f"Processor   : {platform.processor() or 'Not exposed by OS'}")
  print(f"Python Ver. : {platform.python_version()}")
  print("-" * 65)

  # Three workload sizes: Small, Medium, Large
  workloads = [
      ("Small", 1_000),
      ("Medium", 5_000),
      ("Large", 15_000),
  ]

  repeats = 3
  summary = []

  for label, size in workloads:
    print(f"\nRunning {label} workload (Input size = {size:,} integers)...")
    run_times, avg_time = measure_workload(label, size, repeats=repeats)
    summary.append((label, size, run_times, avg_time))

  # Print clean summary table for the report
  print("\n" + "=" * 65)
  print("SUMMARY RESULTS TABLE")
  print("=" * 65)
  print(
      f"{'Workload':<10} | {'Size (n)':<10} | {'Run 1 (s)':<10} |"
      f" {'Run 2 (s)':<10} | {'Run 3 (s)':<10} | {'Avg Time (s)':<12}"
  )
  print("-" * 65)
  for label, size, runs, avg in summary:
    print(
        f"{label:<10} | {size:<10,} | {runs[0]:<10.6f} | {runs[1]:<10.6f} |"
        f" {runs[2]:<10.6f} | {avg:<12.6f}"
    )
  print("=" * 65)


if __name__ == "__main__":
  main()