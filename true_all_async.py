import asyncio
import time

# Async Context Manager
class AsyncResource:
    async def __aenter__(self):
        print("Acquiring resource...")
        await asyncio.sleep(5)
        return self
    
    async def __aexit__(self, exc_type, exc_val, exc_tb):
        print("Releasing resource...")
        await asyncio.sleep(5)
    
    async def process(self, data):
        await asyncio.sleep(5)
        return f"Processed: {data}"

# Async Iterator
class AsyncCounter:
    def __init__(self, limit):
        self.limit = limit
        self.count = 0
    
    def __aiter__(self):
        return self
    
    async def __anext__(self):
        if self.count >= self.limit:
            raise StopAsyncIteration
        await asyncio.sleep(5)
        self.count += 1
        return self.count

# Async Generator
async def async_number_generator(limit):
    for i in range(limit):
        await asyncio.sleep(5)
        yield i * 2

# Regular Coroutines
async def coroutine_one():
    for i in range(3):
        print(f"Coroutine 1: {i}")
        await asyncio.sleep(5)
    return "Result 1"

async def coroutine_two():
    for i in range(3):
        print(f"Coroutine 2: {i}")
        await asyncio.sleep(5)
    return "Result 2"


async def run_context_manager_demo():
    """Run context manager operations as a separate task"""
    async with AsyncResource() as resource:
        result = await resource.process("test")
        print(f"Resource result: {result} at {time.strftime('%H:%M:%S')}")
        await asyncio.sleep(0.5)  # Simulate more work
    return "Context manager done"

async def run_iterator_demo():
    """Run iterator as a separate task"""
    results = []
    async for num in AsyncCounter(5):
        results.append(num)
        print(f"Iterator: {num} at {time.strftime('%H:%M:%S')}")
        await asyncio.sleep(5)  # Simulate processing time
    return results

async def run_generator_demo():
    """Run generator as a separate task"""
    results = []
    async for num in async_number_generator(5):
        results.append(num)
        print(f"Generator: {num} at {time.strftime('%H:%M:%S')}")
        await asyncio.sleep(5)  # Simulate processing time
    return results

async def coroutine_one():
    """Regular coroutine"""
    for i in range(5):
        print(f"Coroutine 1: {i} at {time.strftime('%H:%M:%S')}")
        await asyncio.sleep(0.25)
    return "Coroutine 1 done"

async def coroutine_two():
    """Regular coroutine"""
    for i in range(5):
        print(f"Coroutine 2: {i} at {time.strftime('%H:%M:%S')}")
        await asyncio.sleep(0.35)
    return "Coroutine 2 done"

async def main_concurrent():
    print(f"Start: {time.strftime('%H:%M:%S')}")
    
    # Create tasks for all components to run concurrently
    tasks = [
        asyncio.create_task(run_context_manager_demo(), name="context_mgr"),
        asyncio.create_task(run_iterator_demo(), name="iterator"),
        asyncio.create_task(run_generator_demo(), name="generator"),
        asyncio.create_task(coroutine_one(), name="coro1"),
        asyncio.create_task(coroutine_two(), name="coro2"),
    ]
    
    # Wait for all tasks to complete
    results = await asyncio.gather(*tasks)
    
    print(f"\nEnd: {time.strftime('%H:%M:%S')}")
    print(f"All results: {results}")

# Run the concurrent version
asyncio.run(main_concurrent())