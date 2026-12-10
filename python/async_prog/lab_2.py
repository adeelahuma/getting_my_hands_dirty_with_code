"""
Lab 2: Experiencing and Fixing the Blocking Hazard (asyncio)
Goal: See how blocking the single event-loop thread freezes sibling tasks, and fix it two different ways.

What to build:

Create two coroutines:

A "heartbeat" coroutine that loops 5 times, printing "tick" every 0.3 seconds using a non-blocking sleep.

A "slow worker" coroutine that simulates a blocking call by sleeping for 1.5 seconds using time.sleep(...).

Schedule both concurrently and observe what happens to the "tick" prints while the slow worker runs.

Fix #1 (Async-native): Replace the blocking sleep with a non-blocking async sleep and watch "tick" continue smoothly.

Fix #2 (Legacy blocking function): Keep a synchronous def legacy_blocking_work() function using time.sleep(1.5), and offload it from your coroutine using asyncio.to_thread(...) so the main event loop thread stays unblocked.
"""