import concurrent.futures

def task_submit(task_id):
    print(f"submitting task: {task_id}")
    import time
    time.sleep(2)
    print(f"completed task: {task_id}")
    if task_id > 90:
        return "Failed"
    else:
        return "Success"


def run_multithread_app(pool_size):
    # to create a thread pool
    tasks = [task_id for task_id in range(1,100)]
    results = []
    with concurrent.futures.ProcessPoolExecutor(max_workers=pool_size) as executor:
        futures = [executor.submit(task_submit, task_id) for task_id in tasks]
        for future in futures:
            results.append(future.result())
        

def main():
    POOL_SIZE = 5
    run_multithread_app(pool_size=POOL_SIZE)


if __name__ == '__main__':
    main()
