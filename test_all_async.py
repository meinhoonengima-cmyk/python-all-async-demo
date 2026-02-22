import asyncio
from typing import AsyncIterator, AsyncGenerator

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

# Main function to drive everything
async def main():
    # Create tasks for coroutines
    task1 = asyncio.create_task(coroutine_one())
    task2 = asyncio.create_task(coroutine_two())
    
    # Use async context manager
    async with AsyncResource() as resource:
        # Process some data with the resource
        result = await resource.process("test")
        print(f"Resource result: {result}")
        
        # Run tasks concurrently while using the resource
        await asyncio.sleep(5)
    
    # Iterate through async iterator
    print("\nAsync Iterator results:")
    async for num in AsyncCounter(3):
        print(f"Iterator: {num}")
    
    # Iterate through async generator
    print("\nAsync Generator results:")
    async for num in async_number_generator(3):
        print(f"Generator: {num}")
    
    # Wait for coroutines to complete and get results
    results = await asyncio.gather(task1, task2, return_exceptions=True)
    print(f"\nCoroutine results: {results}")

# Run everything
asyncio.run(main())