# Computing Systems Investigation – Mission 3 (Workload vs. Performance)

This repository contains the working artefact (`workload_test.py`) for **Mission 3 (Option 1: Does workload affect performance?)** of the Computing Systems Individual Assignment.

## Overview
The script benchmarks how increasing input dataset sizes affects CPU execution time using **Selection Sort ($O(n^2)$)** across three reproducible workloads:
- **Small:** 1,000 integers
- **Medium:** 5,000 integers
- **Large:** 15,000 integers

Each workload is executed 3 times on a fresh copy of the seeded dataset (`seed=42`) using `time.perf_counter()` to measure wall-clock execution time accurately.

## Environment Tested
- **Device:** HP OmniBook 5 (Local Execution)
- **Operating System:** Windows 11
- **Processor:** AMD64 Family 26 Model 96 Stepping 0 (AuthenticAMD)
- **Python Version:** 3.15.2

## How to Reproduce / Run
1. Ensure **Python 3.x** is installed on your system (no external libraries are required).
2. Download `workload_test.py` or clone this repository:
   ```bash
   git clone https://github.com/rahulbudania/computing-systems-mission3-workload
   cd computing-systems-mission3-workload
