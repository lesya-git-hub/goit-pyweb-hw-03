from multiprocessing import Pool, cpu_count
from time import perf_counter


def find_factors(number: int) -> list[int]:
    factors = []

    for divisor in range(1, number + 1):
        if number % divisor == 0:
            factors.append(divisor)

    return factors


def factorize_sync(*numbers: int) -> list[list[int]]:
    return [find_factors(number) for number in numbers]


def factorize_parallel(*numbers: int) -> list[list[int]]:
    with Pool(cpu_count()) as pool:
        result = pool.map(find_factors, numbers)

    return result


def main() -> None:
    numbers = (128, 255, 99999, 10651060)

    start = perf_counter()
    result_sync = factorize_sync(*numbers)
    end = perf_counter()

    print("Synchronous result:")
    print(result_sync)
    print(f"Synchronous time: {end - start:.4f} seconds")

    start = perf_counter()
    result_parallel = factorize_parallel(*numbers)
    end = perf_counter()

    print("\nParallel result:")
    print(result_parallel)
    print(f"Parallel time: {end - start:.4f} seconds")

    a, b, c, d = result_parallel

    assert a == [1, 2, 4, 8, 16, 32, 64, 128]
    assert b == [1, 3, 5, 15, 17, 51, 85, 255]
    assert c == [1, 3, 9, 41, 123, 271, 369, 813, 2439, 11111, 33333, 99999]
    assert d == [
        1, 2, 4, 5, 7, 10, 14, 20, 28, 35, 70, 140,
        76079, 152158, 304316, 380395, 532553, 760790,
        1065106, 1521580, 2130212, 2662765, 5325530, 10651060
    ]

    print("\nAll tests passed.")


if __name__ == "__main__":
    main()