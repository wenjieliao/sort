from collections import defaultdict
import math


def sort_design(arr, depth_limit=64):
    if not arr:
        return []

    # ========== 一步处理：哈希计数去重 ==========
    #defaultdict为有默认值的字典
    count = defaultdict(int)
    #从数组拿出元素然后计数
    for v in arr:
        count[v] += 1
    #count的键值存入unique vals
    unique_vals = list(count.keys())

    #判断是否unique只有一个元素，有就返回，没有就没有返回值
    if len(unique_vals) == 1:
        v = unique_vals[0]
        return [v] * count[v]

    # ========== 二步处理：递归反算入桶 ==========
    def recursive_sort(vals, depth=0):
        k = len(vals)

        #元素为0或1返回自身列表
        if k <= 1:
            return list(vals)
        #递归深度大于depth limit，用sored
        if depth > depth_limit:
            return sorted(vals)

        min_v = min(vals)
        max_v = max(vals)

        #保险代码，一般不触发
        if max_v == min_v:
            return list(vals)

        den = max_v - min_v
        #循环k次，创造k个空列表，放到一个大列表
        buckets = [[] for _ in range(k)]


        for v in vals:
            num = (v - min_v) * (k - 1)
            # 反算位置，四舍五入，强制转 int
            idx = math.floor(num / den + 0.5)

            #小于0，就记录为0.大于k，设为k-1.  下标是0到k-1
            if idx < 0:
                idx = 0
            elif idx >= k:
                idx = k - 1
            #把v放到对应算出来的下标再添加到小列表
            buckets[idx].append(v)

        #result存最终排序后的列表
        result = []
        for bucket in buckets:
            #保险，一般不触发
            if not bucket:
                continue

            #小列表为1，就刚好排入result
            if len(bucket) == 1:
                result.append(bucket[0])
                #这个也是保险，理论上不可能落到这
            elif len(bucket) == k:
                # 所有元素落同一个桶，反算无区分度，直接排序兜底
                result.extend(sorted(bucket))
            else:
                result.extend(recursive_sort(bucket, depth + 1))

        return result

    ordered_unique = recursive_sort(unique_vals)

    # ========== 最后：按频次展开 ==========
    result = []
    for v in ordered_unique:
        #把每个元素按之前的计数乘回来
        result.extend([v] * count[v])

    return result


# ========== 测试 ==========
if __name__ == "__main__":
    import random

    tests = [
        [],
        [1],
        [2, 2, 2],
        [3, 1, 2],
        [5, 1, 5, 3, 2, 2, 8, 8, 8],
        [0, 100, 50, 25, 75],
        [1, 100, 10000, 1000000, 100000000],
        [10, 9, 8, 7, 6, 5, 4, 3, 2, 1],
        [-5, -5, -1, 0, 0, 3, 3, 3, 9],
        [7] * 1000,
    ]

    for t in tests:
        print(t)
        got = sort_design(t)
        print(got)
        expected = sorted(t)
        assert got == expected, f"失败:\n输入: {t}\n得到: {got}\n期望: {expected}"

    for _ in range(500):
        n = random.randint(0, 500)
        arr = [random.randint(-1000, 1000) for _ in range(n)]
        got = sort_design(arr)
        expected = sorted(arr)
        assert got == expected, f"随机测试失败: {arr[:50]}"

    for _ in range(200):
        n = random.randint(0, 300)
        arr = [round(random.uniform(-100, 100), 3) for _ in range(n)]
        got = sort_design(arr)
        expected = sorted(arr)
        assert got == expected, f"浮点测试失败: {arr[:20]}"

    for _ in range(100):
        n = random.randint(0, 800)
        arr = [random.randint(1, 10) for _ in range(n)]
        got = sort_design(arr)
        expected = sorted(arr)
        assert got == expected, f"重复值测试失败: {arr[:30]}"

    input("按 Enter 键继续...")
    print("所有测试通过")