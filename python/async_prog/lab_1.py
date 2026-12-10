"""
Lab 1: Coroutines, Tasks, and Overlapping I/O (asyncio)
Goal: Feel the difference between sequential awaiting and concurrent Task scheduling on an event loop.

What to build:

Write an async def coroutine that simulates an I/O call (like fetching an endpoint) by accepting a task name and a delay (say, 1.0 second), printing when it starts, awaiting a non-blocking sleep, and returning a result string.

In an async def main() runner, time how long it takes to run 3 calls sequentially by calling and awaiting each coroutine one after another.

Next, time how long it takes when you schedule all 3 calls concurrently—try doing this once with asyncio.create_task() (and awaiting the tasks) and once using asyncio.TaskGroup (or asyncio.gather()).

Verify: Confirm the sequential run takes ~3 seconds while the concurrent runs finish in ~1 second.
"""

async def get_data(task_name: str, 
                   delay: int):
    print(f"Fetching data for task {task_name}")
    pass


async def main():
    pass
