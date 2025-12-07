import numpy as np
from numba import njit
from multiprocessing import Pool, cpu_count


# -------------------------------------------------
# Numba JIT 加速的核心函数（纯计算）
# -------------------------------------------------
@njit(fastmath=True)
def encode(x, y):
    return (x << 4) | y


@njit(fastmath=True)
def decode(x):
    a = (x >> 4) & 0x0F
    b = x & 0x0F
    return a, b


@njit(fastmath=True)
def move(x, cnt):
    a, b = decode(x)
    if cnt == 0:
        b = (b + 1) % 16
    elif cnt == 1:
        b = (b - 1) % 16
    elif cnt == 2:
        a = (a + 1) % 16
    elif cnt == 3:
        a = (a - 1) % 16
    return encode(a, b)


@njit(fastmath=True)
def calculate_jit(seed):
    np.random.seed(seed)

    x = np.random.randint(0, 16)
    y = np.random.randint(0, 16)
    cnt1 = encode(x, y)

    x1 = np.random.randint(0, 16)
    y1 = np.random.randint(0, 16)
    cnt2 = encode(x1, y1)

    count = 0
    while cnt1 != cnt2:
        cnt1 = move(cnt1, np.random.randint(0, 4))
        cnt2 = move(cnt2, np.random.randint(0, 4))
        count += 1

    return count


# -------------------------------------------------
# 进程执行的函数（包装一下）
# -------------------------------------------------
def worker(seed):
    return calculate_jit(seed)


# -------------------------------------------------
# 启动多进程池 + 批量执行 JIT 后计算
# -------------------------------------------------
def run_simulation(total=10000):
    workers = cpu_count()
    print(f"CPU 核心数：{workers}，启动多进程 + Numba JIT 并行计算…")

    # 第一次调用用于触发 JIT 编译（一次性成本）
    print("正在编译 JIT…（仅第一次耗时）")
    calculate_jit(1)

    seeds = np.random.randint(1, 10**9, size=total)

    with Pool(workers) as pool:
        results = pool.map(worker, seeds)

    # 输出结果（可按需关闭）
    for r in results:
        print(r)

    avg = sum(results) / total
    print(f"\n平均次数：{avg}")


# -------------------------------------------------
# 主入口
# -------------------------------------------------
if __name__ == "__main__":
    run_simulation(200)  # 你可以改成 100000 或更多
