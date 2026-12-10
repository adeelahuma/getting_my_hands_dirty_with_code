"""
Lab 4: CPU-Bound Work — threading vs. multiprocessing
Goal: Observe the GIL bottleneck on CPU-bound work and see multi-core parallelism in action.

What to build:

Write a pure-Python CPU-heavy function—for example, summing squares (i * i) in a loop up to 25_000_000.

Measure the wall-clock time (time.perf_counter()) to run that function 4 times:

Run A (Sequential): A plain for loop calling the function 4 times.

Run B (Multithreaded): Using concurrent.futures.ThreadPoolExecutor(max_workers=4) (or 4 threading.Threads).

Run C (Multiprocessing): Using concurrent.futures.ProcessPoolExecutor(max_workers=4) (or multiprocessing.Pool(4)), remembering to guard your entry point with if __name__ == "__main__":.

Verify: Compare the timings—Run A and Run B should take roughly similar time due to the GIL, while Run C should drop noticeably on a multi-core CPU.

"""