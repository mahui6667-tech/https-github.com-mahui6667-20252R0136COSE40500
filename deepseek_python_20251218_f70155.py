import multiprocessing
import time
import os

def worker_process(name, duration):
    """工作进程函数"""
    print(f"Worker {name} (PID: {os.getpid()}) started")
    time.sleep(duration)
    print(f"Worker {name} finished")
    return f"Worker {name} result"

def calculate_square(x):
    """计算平方的函数"""
    time.sleep(0.5)
    return x * x

def parallel_processing_example():
    """并行处理示例"""
    
    # 使用进程池
    with multiprocessing.Pool(processes=4) as pool:
        # 并行计算1-10的平方
        results = pool.map(calculate_square, range(1, 11))
        print("Squares:", results)
        
        # 异步执行
        async_results = []
        for i in range(5):
            result = pool.apply_async(worker_process, args=(f"Async-{i}", 1))
            async_results.append(result)
        
        # 获取异步结果
        for result in async_results:
            print(result.get())

def process_communication():
    """进程间通信示例"""
    
    # 使用队列进行进程间通信
    queue = multiprocessing.Queue()
    
    def producer(q):
        """生产者进程"""
        for i in range(5):
            q.put(f"Message {i}")
            time.sleep(0.1)
        q.put("DONE")
    
    def consumer(q):
        """消费者进程"""
        while True:
            item = q.get()
            if item == "DONE":
                break
            print(f"Consumed: {item}")
    
    producer_process = multiprocessing.Process(target=producer, args=(queue,))
    consumer_process = multiprocessing.Process(target=consumer, args=(queue,))
    
    producer_process.start()
    consumer_process.start()
    
    producer_process.join()
    consumer_process.join()

if __name__ == '__main__':
    print("=== 并行处理示例 ===")
    parallel_processing_example()
    
    print("\n=== 进程通信示例 ===")
    process_communication()