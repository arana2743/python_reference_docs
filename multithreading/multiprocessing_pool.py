import multiprocessing 

def task_worker(task_id):
    print(f"worker running for task_id: {task_id}")
    import time
    time.sleep(2)
    print(f"worker completed for task_id: {task_id}")
    if task_id > 90:
        return "Success"
    else:
        return "Failed" if task_id %2 == 0 else "Success"


def run_multiprocess_app(pool_size):
    tasks = [task_id for task_id in range(1,100)]
    results = None
    with multiprocessing.Pool(processes=pool_size) as pool:
        results = pool.map(task_worker, tasks)
    print(f"results all: \n {results}")


def main():
    POOL_SIZE = 5
    run_multiprocess_app(pool_size=POOL_SIZE)


if __name__ == '__main__':
    main()
