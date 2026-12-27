import multiprocessing
import time
import random


def square(x):
    # 処理時間をランダムにして並列効果を見やすくする
    time.sleep(random.uniform(1, 5))
    result = x * x
    print(f"{x} の2乗は {result}")
    return result


if __name__ == "__main__":
    data = [random.randint(0, 10) for i in range(10)]
    print(f'Input: {data=}')
    cnt = 0

    with multiprocessing.Pool(processes=4) as pool:
        print("並列処理開始（imap_unordered使用）")
        for result in pool.imap_unordered(square, data):
            if result > 30:
                cnt += 1
                print(f'Now Count: {cnt=}')
            if cnt >= 5:
                print('cnt = 5. process complete.')
                pool.terminate()
                break
            print(f"完了: {result}")
        print("すべての処理が完了しました。")
