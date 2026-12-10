"""
Lab 3: Race Conditions & Thread Safety (threading + Lock)
Goal: Prove to yourself why Python's GIL does not prevent data corruption in multithreaded code, then fix it with a mutex.

What to build:

Create a shared global integer counter = 0.

Write a worker function that loops 100,000 times and increments counter by 1 on each iteration. (Hint: if modern Python optimizes tight loops too fast to see the race easily, force a tiny yield inside the loop—such as reading temp = counter, calling time.sleep(0) or doing a small operation, and assigning counter = temp + 1.)

Spawn 5 threading.Thread workers, start them all, and .join() them all. Print the final value of counter vs. the expected 500,000.

Fix it: Introduce a threading.Lock() and protect the critical section with a with lock: block. Re-run and verify counter reaches 500,000 every single time.

"""