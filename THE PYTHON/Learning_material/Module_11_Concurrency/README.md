# Module 11: Concurrency & Async Programming

## 🎯 Learning Objectives

By the end of this module, you will:

-   Understand concurrency vs parallelism
-   Master threading and multiprocessing
-   Work with async/await and asyncio
-   Handle synchronization and communication between threads/processes
-   Optimize performance with concurrent programming
-   Avoid common concurrency pitfalls

## 📖 Theory

### Concurrency vs Parallelism

**Concurrency** is about dealing with lots of things at once (task switching), while **Parallelism** is about doing lots of things at the same time (truly simultaneous execution).

```python
import time
import threading
import asyncio

# Sequential execution
def sequential_example():
    def task(name, duration):
        print(f"Starting {name}")
        time.sleep(duration)
        print(f"Finished {name}")
    
    start = time.time()
    task("Task 1", 2)
    task("Task 2", 2)
    task("Task 3", 2)
    print(f"Sequential total time: {time.time() - start:.2f} seconds")

# Concurrent execution with threads
def concurrent_example():
    def task(name, duration):
        print(f"Starting {name}")
        time.sleep(duration)
        print(f"Finished {name}")
    
    start = time.time()
    threads = []
    
    for i, duration in enumerate([2, 2, 2], 1):
        thread = threading.Thread(target=task, args=(f"Task {i}", duration))
        threads.append(thread)
        thread.start()
    
    for thread in threads:
        thread.join()
    
    print(f"Concurrent total time: {time.time() - start:.2f} seconds")

# Async execution
async def async_example():
    async def task(name, duration):
        print(f"Starting {name}")
        await asyncio.sleep(duration)
        print(f"Finished {name}")
    
    start = time.time()
    
    tasks = [
        task("Task 1", 2),
        task("Task 2", 2),
        task("Task 3", 2)
    ]
    
    await asyncio.gather(*tasks)
    print(f"Async total time: {time.time() - start:.2f} seconds")
```

### When to Use Each Approach

| Approach | Best For | Example Use Cases |
|----------|----------|-------------------|
| **Threading** | I/O-bound tasks | File operations, network requests, database queries |
| **Multiprocessing** | CPU-bound tasks | Mathematical calculations, image processing, data analysis |
| **Async/Await** | I/O-bound with many tasks | Web scraping, API calls, chat applications |

## Threading

Threading allows multiple threads to exist within the same process, sharing memory space.

### Basic Threading

```python
import threading
import time
import queue

# Simple thread example
def worker(name, delay):
    for i in range(3):
        print(f"Worker {name}: iteration {i}")
        time.sleep(delay)
    print(f"Worker {name} finished")

# Create and start threads
thread1 = threading.Thread(target=worker, args=("A", 1))
thread2 = threading.Thread(target=worker, args=("B", 1.5))

thread1.start()
thread2.start()

# Wait for threads to complete
thread1.join()
thread2.join()
print("All threads completed")
```

### Thread Synchronization

#### Locks - Prevent Race Conditions

```python
import threading
import time

# Shared resource
counter = 0
lock = threading.Lock()

def increment_counter(name, iterations):
    global counter
    for i in range(iterations):
        # Without lock - race condition
        # counter += 1
        
        # With lock - thread-safe
        with lock:
            current = counter
            time.sleep(0.0001)  # Simulate some work
            counter = current + 1
        
        if i % 10000 == 0:
            print(f"Thread {name}: {counter}")

# Create threads
threads = []
for i in range(5):
    thread = threading.Thread(target=increment_counter, args=(f"T{i}", 20000))
    threads.append(thread)
    thread.start()

for thread in threads:
    thread.join()

print(f"Final counter value: {counter}")
```

#### Semaphores - Limit Resource Access

```python
import threading
import time
import random

# Semaphore allows maximum 3 threads to access resource
semaphore = threading.Semaphore(3)

def access_resource(thread_id):
    with semaphore:
        print(f"Thread {thread_id} acquired resource")
        # Simulate work
        time.sleep(random.uniform(1, 3))
        print(f"Thread {thread_id} released resource")

# Create 10 threads but only 3 can access resource simultaneously
threads = []
for i in range(10):
    thread = threading.Thread(target=access_resource, args=(i,))
    threads.append(thread)
    thread.start()

for thread in threads:
    thread.join()
```

#### Condition Variables - Coordinate Threads

```python
import threading
import time
import random

class Buffer:
    def __init__(self, size):
        self.buffer = []
        self.size = size
        self.condition = threading.Condition()
    
    def put(self, item):
        with self.condition:
            while len(self.buffer) >= self.size:
                print(f"Buffer full, producer waiting...")
                self.condition.wait()
            
            self.buffer.append(item)
            print(f"Produced: {item}, Buffer size: {len(self.buffer)}")
            self.condition.notify_all()
    
    def get(self):
        with self.condition:
            while len(self.buffer) == 0:
                print(f"Buffer empty, consumer waiting...")
                self.condition.wait()
            
            item = self.buffer.pop(0)
            print(f"Consumed: {item}, Buffer size: {len(self.buffer)}")
            self.condition.notify_all()
            return item

def producer(buffer, producer_id):
    for i in range(5):
        item = f"P{producer_id}-Item{i}"
        buffer.put(item)
        time.sleep(random.uniform(0.1, 0.5))

def consumer(buffer, consumer_id):
    for i in range(3):
        item = buffer.get()
        time.sleep(random.uniform(0.2, 0.8))

# Usage
buffer = Buffer(3)

# Create producers and consumers
threads = []
for i in range(2):
    t = threading.Thread(target=producer, args=(buffer, i))
    threads.append(t)
    t.start()

for i in range(3):
    t = threading.Thread(target=consumer, args=(buffer, i))
    threads.append(t)
    t.start()

for t in threads:
    t.join()
```

### Thread Pools

```python
from concurrent.futures import ThreadPoolExecutor, as_completed
import requests
import time

def fetch_url(url):
    """Simulate fetching URL"""
    try:
        response = requests.get(url, timeout=5)
        return f"{url}: {response.status_code} ({len(response.content)} bytes)"
    except Exception as e:
        return f"{url}: Error - {e}"

urls = [
    "https://httpbin.org/delay/1",
    "https://httpbin.org/delay/2", 
    "https://httpbin.org/json",
    "https://httpbin.org/headers",
    "https://httpbin.org/user-agent"
]

# Using ThreadPoolExecutor
start_time = time.time()

with ThreadPoolExecutor(max_workers=3) as executor:
    # Submit all tasks
    future_to_url = {executor.submit(fetch_url, url): url for url in urls}
    
    # Process completed tasks
    for future in as_completed(future_to_url):
        url = future_to_url[future]
        try:
            result = future.result()
            print(result)
        except Exception as exc:
            print(f"{url} generated an exception: {exc}")

print(f"Total time: {time.time() - start_time:.2f} seconds")
```

## Multiprocessing

Multiprocessing creates separate processes, each with its own memory space.

### Basic Multiprocessing

```python
import multiprocessing
import time
import os

def cpu_intensive_task(name, iterations):
    """Simulate CPU-intensive work"""
    print(f"Process {name} (PID: {os.getpid()}) started")
    
    total = 0
    for i in range(iterations):
        total += i ** 2
        if i % 1000000 == 0:
            print(f"Process {name}: {i/iterations*100:.1f}% complete")
    
    print(f"Process {name} finished. Result: {total}")
    return total

if __name__ == "__main__":
    start_time = time.time()
    
    # Create processes
    processes = []
    iterations = 10000000
    
    for i in range(4):
        process = multiprocessing.Process(
            target=cpu_intensive_task, 
            args=(f"P{i}", iterations)
        )
        processes.append(process)
        process.start()
    
    # Wait for all processes to complete
    for process in processes:
        process.join()
    
    print(f"All processes completed in {time.time() - start_time:.2f} seconds")
```

### Process Pools

```python
from multiprocessing import Pool
import math

def calculate_prime_count(n):
    """Count prime numbers up to n"""
    def is_prime(num):
        if num < 2:
            return False
        for i in range(2, int(math.sqrt(num)) + 1):
            if num % i == 0:
                return False
        return True
    
    count = sum(1 for i in range(2, n) if is_prime(i))
    return f"Primes up to {n}: {count}"

if __name__ == "__main__":
    numbers = [10000, 20000, 30000, 40000, 50000]
    
    start_time = time.time()
    
    # Using Process Pool
    with Pool(processes=4) as pool:
        results = pool.map(calculate_prime_count, numbers)
    
    for result in results:
        print(result)
    
    print(f"Total time: {time.time() - start_time:.2f} seconds")
```

### Inter-Process Communication

#### Queues

```python
import multiprocessing
import time
import random

def producer(queue, producer_id):
    """Produce items and put them in queue"""
    for i in range(5):
        item = f"Producer-{producer_id}-Item-{i}"
        queue.put(item)
        print(f"Produced: {item}")
        time.sleep(random.uniform(0.1, 0.5))
    
    # Signal completion
    queue.put(None)

def consumer(queue, consumer_id):
    """Consume items from queue"""
    while True:
        item = queue.get()
        if item is None:
            # Put None back for other consumers
            queue.put(None)
            break
        
        print(f"Consumer-{consumer_id} consumed: {item}")
        time.sleep(random.uniform(0.2, 0.8))

if __name__ == "__main__":
    # Create queue
    queue = multiprocessing.Queue()
    
    # Create processes
    processes = []
    
    # Producer processes
    for i in range(2):
        p = multiprocessing.Process(target=producer, args=(queue, i))
        processes.append(p)
        p.start()
    
    # Consumer processes
    for i in range(3):
        p = multiprocessing.Process(target=consumer, args=(queue, i))
        processes.append(p)
        p.start()
    
    # Wait for all processes
    for p in processes:
        p.join()
```

#### Shared Memory

```python
import multiprocessing
import ctypes

def worker(shared_array, start_idx, end_idx, worker_id):
    """Worker process that modifies shared array"""
    for i in range(start_idx, end_idx):
        shared_array[i] = shared_array[i] ** 2
    print(f"Worker {worker_id} completed processing indices {start_idx}-{end_idx-1}")

if __name__ == "__main__":
    # Create shared array
    array_size = 1000000
    shared_array = multiprocessing.Array(ctypes.c_double, range(array_size))
    
    print(f"Initial array sum: {sum(shared_array[:10])}")  # First 10 elements
    
    # Create processes to work on different parts of the array
    processes = []
    num_processes = 4
    chunk_size = array_size // num_processes
    
    for i in range(num_processes):
        start_idx = i * chunk_size
        end_idx = (i + 1) * chunk_size if i < num_processes - 1 else array_size
        
        process = multiprocessing.Process(
            target=worker, 
            args=(shared_array, start_idx, end_idx, i)
        )
        processes.append(process)
        process.start()
    
    # Wait for all processes
    for process in processes:
        process.join()
    
    print(f"Final array sum (first 10): {sum(shared_array[:10])}")
```

## Asynchronous Programming

Async programming allows you to write concurrent code using async/await syntax.

### Basic Async/Await

```python
import asyncio
import aiohttp
import time

async def fetch_data(session, url):
    """Async function to fetch data from URL"""
    try:
        async with session.get(url) as response:
            data = await response.text()
            return f"{url}: {response.status} ({len(data)} chars)"
    except Exception as e:
        return f"{url}: Error - {e}"

async def main():
    urls = [
        "https://httpbin.org/delay/1",
        "https://httpbin.org/delay/2",
        "https://httpbin.org/json",
        "https://httpbin.org/headers",
        "https://httpbin.org/user-agent"
    ]
    
    start_time = time.time()
    
    async with aiohttp.ClientSession() as session:
        # Create all tasks
        tasks = [fetch_data(session, url) for url in urls]
        
        # Wait for all tasks to complete
        results = await asyncio.gather(*tasks)
        
        for result in results:
            print(result)
    
    print(f"Total time: {time.time() - start_time:.2f} seconds")

# Run the async function
if __name__ == "__main__":
    asyncio.run(main())
```

### Async Context Managers

```python
import asyncio
import aiofiles

class AsyncFileManager:
    def __init__(self, filename, mode):
        self.filename = filename
        self.mode = mode
        self.file = None
    
    async def __aenter__(self):
        print(f"Opening {self.filename}")
        self.file = await aiofiles.open(self.filename, self.mode)
        return self.file
    
    async def __aexit__(self, exc_type, exc_val, exc_tb):
        print(f"Closing {self.filename}")
        await self.file.close()

async def async_file_operations():
    # Using async context manager
    async with AsyncFileManager("test.txt", "w") as file:
        await file.write("Hello, async world!\n")
        await file.write("This is asynchronous file I/O\n")
    
    # Reading the file
    async with AsyncFileManager("test.txt", "r") as file:
        content = await file.read()
        print("File content:")
        print(content)

# asyncio.run(async_file_operations())
```

### Async Generators and Iterators

```python
import asyncio
import random

async def async_data_generator():
    """Async generator that yields data"""
    for i in range(10):
        # Simulate async data fetching
        await asyncio.sleep(random.uniform(0.1, 0.5))
        yield f"Data item {i}"

async def process_async_data():
    """Process data from async generator"""
    async for item in async_data_generator():
        print(f"Processing: {item}")
        # Simulate processing time
        await asyncio.sleep(0.1)

# Custom async iterator
class AsyncCounter:
    def __init__(self, start, end):
        self.start = start
        self.end = end
    
    def __aiter__(self):
        return self
    
    async def __anext__(self):
        if self.start >= self.end:
            raise StopAsyncIteration
        
        # Simulate async work
        await asyncio.sleep(0.1)
        self.start += 1
        return self.start - 1

async def use_async_iterator():
    async for number in AsyncCounter(1, 6):
        print(f"Number: {number}")

# Run examples
# asyncio.run(process_async_data())
# asyncio.run(use_async_iterator())
```

### Async Task Management

```python
import asyncio
import random

async def background_task(name, duration):
    """Background task that runs for specified duration"""
    print(f"Background task {name} started")
    try:
        await asyncio.sleep(duration)
        print(f"Background task {name} completed")
        return f"Result from {name}"
    except asyncio.CancelledError:
        print(f"Background task {name} was cancelled")
        raise

async def task_management_example():
    # Create multiple tasks
    tasks = []
    for i in range(5):
        task = asyncio.create_task(
            background_task(f"Task-{i}", random.uniform(1, 3))
        )
        tasks.append(task)
    
    try:
        # Wait for all tasks with timeout
        results = await asyncio.wait_for(
            asyncio.gather(*tasks), 
            timeout=2.0
        )
        print("All tasks completed:", results)
        
    except asyncio.TimeoutError:
        print("Tasks timed out, cancelling remaining tasks")
        for task in tasks:
            if not task.done():
                task.cancel()
        
        # Wait for cancellation to complete
        await asyncio.gather(*tasks, return_exceptions=True)

# asyncio.run(task_management_example())
```

## Advanced Concurrency Patterns

### Producer-Consumer with Asyncio

```python
import asyncio
import random

class AsyncQueue:
    def __init__(self, maxsize=0):
        self.queue = asyncio.Queue(maxsize=maxsize)
    
    async def producer(self, producer_id, num_items):
        """Produce items and add to queue"""
        for i in range(num_items):
            item = f"Producer-{producer_id}-Item-{i}"
            await self.queue.put(item)
            print(f"Produced: {item}")
            await asyncio.sleep(random.uniform(0.1, 0.5))
        
        # Signal completion
        await self.queue.put(None)
    
    async def consumer(self, consumer_id):
        """Consume items from queue"""
        while True:
            item = await self.queue.get()
            if item is None:
                # Put None back for other consumers
                await self.queue.put(None)
                break
            
            print(f"Consumer-{consumer_id} consumed: {item}")
            await asyncio.sleep(random.uniform(0.2, 0.8))
            self.queue.task_done()

async def async_producer_consumer():
    queue = AsyncQueue(maxsize=5)
    
    # Create tasks
    tasks = []
    
    # Producer tasks
    for i in range(2):
        task = asyncio.create_task(queue.producer(i, 5))
        tasks.append(task)
    
    # Consumer tasks
    for i in range(3):
        task = asyncio.create_task(queue.consumer(i))
        tasks.append(task)
    
    # Wait for all tasks
    await asyncio.gather(*tasks)

# asyncio.run(async_producer_consumer())
```

### Rate Limiting

```python
import asyncio
import time
from collections import deque

class AsyncRateLimiter:
    def __init__(self, max_calls, time_window):
        self.max_calls = max_calls
        self.time_window = time_window
        self.calls = deque()
        self.lock = asyncio.Lock()
    
    async def acquire(self):
        async with self.lock:
            now = time.time()
            
            # Remove old calls outside the time window
            while self.calls and self.calls[0] <= now - self.time_window:
                self.calls.popleft()
            
            # If we're at the limit, wait
            if len(self.calls) >= self.max_calls:
                sleep_time = self.calls[0] + self.time_window - now
                if sleep_time > 0:
                    await asyncio.sleep(sleep_time)
                    return await self.acquire()
            
            # Record this call
            self.calls.append(now)

async def api_call(limiter, call_id):
    """Simulate API call with rate limiting"""
    await limiter.acquire()
    print(f"API call {call_id} at {time.strftime('%H:%M:%S')}")
    # Simulate API processing time
    await asyncio.sleep(0.1)

async def rate_limiting_example():
    # Allow 5 calls per 2 seconds
    limiter = AsyncRateLimiter(max_calls=5, time_window=2)
    
    # Create 20 API calls
    tasks = []
    for i in range(20):
        task = asyncio.create_task(api_call(limiter, i))
        tasks.append(task)
    
    await asyncio.gather(*tasks)
```

## 💻 Hands-On Examples

### Example 1: Web Scraper with Async

```python
import asyncio
import aiohttp
from bs4 import BeautifulSoup
import time

class AsyncWebScraper:
    def __init__(self, max_concurrent=10):
        self.semaphore = asyncio.Semaphore(max_concurrent)
        self.session = None
    
    async def __aenter__(self):
        self.session = aiohttp.ClientSession()
        return self
    
    async def __aexit__(self, exc_type, exc_val, exc_tb):
        await self.session.close()
    
    async def fetch_page(self, url):
        async with self.semaphore:
            try:
                async with self.session.get(url, timeout=10) as response:
                    if response.status == 200:
                        content = await response.text()
                        return {"url": url, "content": content, "status": "success"}
                    else:
                        return {"url": url, "error": f"HTTP {response.status}", "status": "error"}
            except Exception as e:
                return {"url": url, "error": str(e), "status": "error"}
    
    async def extract_title(self, page_data):
        if page_data["status"] == "success":
            soup = BeautifulSoup(page_data["content"], 'html.parser')
            title = soup.find('title')
            return {
                "url": page_data["url"],
                "title": title.text.strip() if title else "No title",
                "status": "success"
            }
        return page_data

async def scraping_example():
    urls = [
        "https://httpbin.org/html",
        "https://httpbin.org/json", 
        "https://example.com",
        "https://httpbin.org/status/200",
        "https://httpbin.org/delay/1"
    ]
    
    start_time = time.time()
    
    async with AsyncWebScraper(max_concurrent=5) as scraper:
        # Fetch all pages
        page_tasks = [scraper.fetch_page(url) for url in urls]
        pages = await asyncio.gather(*page_tasks)
        
        # Extract titles
        title_tasks = [scraper.extract_title(page) for page in pages]
        results = await asyncio.gather(*title_tasks)
    
    for result in results:
        if result["status"] == "success":
            print(f"{result['url']}: {result['title']}")
        else:
            print(f"{result['url']}: Error - {result['error']}")
    
    print(f"Scraped {len(urls)} URLs in {time.time() - start_time:.2f} seconds")

# asyncio.run(scraping_example())
```

### Example 2: Concurrent File Processor

```python
import asyncio
import aiofiles
import os
import json
from concurrent.futures import ProcessPoolExecutor

def process_large_file(filepath):
    """CPU-intensive processing (runs in separate process)"""
    word_count = {}
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            for line in f:
                words = line.strip().split()
                for word in words:
                    word = word.lower().strip('.,!?";')
                    word_count[word] = word_count.get(word, 0) + 1
        
        return {
            "file": os.path.basename(filepath),
            "total_words": sum(word_count.values()),
            "unique_words": len(word_count),
            "top_words": sorted(word_count.items(), key=lambda x: x[1], reverse=True)[:10]
        }
    except Exception as e:
        return {"file": os.path.basename(filepath), "error": str(e)}

class FileProcessor:
    def __init__(self):
        self.process_executor = ProcessPoolExecutor(max_workers=4)
    
    async def process_files_async(self, filepaths):
        """Process multiple files concurrently"""
        loop = asyncio.get_event_loop()
        
        # Use process pool for CPU-intensive work
        tasks = []
        for filepath in filepaths:
            task = loop.run_in_executor(self.process_executor, process_large_file, filepath)
            tasks.append(task)
        
        results = await asyncio.gather(*tasks)
        return results
    
    async def save_results(self, results, output_file):
        """Save results to JSON file asynchronously"""
        async with aiofiles.open(output_file, 'w') as f:
            await f.write(json.dumps(results, indent=2))
    
    async def cleanup(self):
        """Cleanup resources"""
        self.process_executor.shutdown(wait=True)

async def file_processing_example():
    # Create sample files for demonstration
    sample_files = []
    for i in range(3):
        filename = f"sample_{i}.txt"
        async with aiofiles.open(filename, 'w') as f:
            content = f"This is sample file {i}. " * 100
            await f.write(content)
        sample_files.append(filename)
    
    processor = FileProcessor()
    
    try:
        # Process files
        print("Processing files...")
        start_time = time.time()
        
        results = await processor.process_files_async(sample_files)
        
        # Save results
        await processor.save_results(results, "processing_results.json")
        
        print(f"Processed {len(sample_files)} files in {time.time() - start_time:.2f} seconds")
        
        for result in results:
            if "error" not in result:
                print(f"{result['file']}: {result['total_words']} words, {result['unique_words']} unique")
            else:
                print(f"{result['file']}: Error - {result['error']}")
    
    finally:
        await processor.cleanup()
        
        # Cleanup sample files
        for filename in sample_files + ["processing_results.json"]:
            try:
                os.remove(filename)
            except FileNotFoundError:
                pass

# asyncio.run(file_processing_example())
```

## 🏋️ Practice Exercises

### Exercise 1: Thread-Safe Counter
Implement a thread-safe counter class with increment, decrement, and reset methods.

### Exercise 2: Producer-Consumer Buffer
Create a bounded buffer implementation using threading primitives.

### Exercise 3: Async Web Crawler
Build an async web crawler that respects robots.txt and implements proper rate limiting.

### Exercise 4: Parallel Image Processor
Create a system that processes images in parallel using multiprocessing.

## 🎯 Mini Projects

### Project 1: Download Manager
Build a concurrent download manager:
- Support for multiple simultaneous downloads
- Progress tracking
- Retry logic for failed downloads
- Bandwidth limiting

### Project 2: Chat Server
Create an async chat server:
- Multiple client support
- Room-based messaging
- User authentication
- Message history

### Project 3: Data Pipeline
Build a concurrent data processing pipeline:
- Multiple stages with different processing requirements
- Backpressure handling
- Error recovery
- Performance monitoring

## 🔍 Common Pitfalls

1. **GIL Limitations**: Python's GIL limits true parallelism for threads
2. **Race Conditions**: Always use proper synchronization
3. **Deadlocks**: Be careful with lock ordering
4. **Resource Leaks**: Always clean up threads, processes, and async resources
5. **Blocking Operations**: Don't use blocking calls in async code

## 📚 Additional Resources

- "Python Concurrency with asyncio" by Matthew Fowler
- Python's asyncio documentation
- threading module documentation  
- multiprocessing module documentation

---

_This module covers the essential concepts for writing efficient concurrent and asynchronous Python programs._
