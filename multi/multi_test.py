from multiprocessing import Value, Process
from concurrent.futures import ProcessPoolExecutor, as_completed
import time
import random


def task(x: int) -> int:
    t = random.randint(1, 20)
    time.sleep(t)
    print(f'fuction_print: {x=}, {t=}')
    return x


if __name__ == '__main__':
    st = time.time()
    with ProcessPoolExecutor(max_workers=4) as executor:
        batch_size = 15
        results = []
        iter  = 0
        data = [i for i in range(5)]
        futures = [executor.submit(task, data) for _ in range(batch_size)]
        for future in as_completed(futures):
            iter += 1
            print(f'task done. no={iter}. {time.time() - st}[s]')
            print(f'loop_print: {future.result()}')
            results.append(future.result())
            if len(results) >= 6:
                future.add_done_callback(lambda fut: executor.shutdown())
                break
    print(f'end. {time.time() - st}[s]')
    print(results)