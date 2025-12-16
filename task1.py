def find_min_max_dc(arr, low, high):
    if low == high:
        return (arr[low], arr[low])

    elif low == high - 1:
        if arr[low] < arr[high]:
            return (arr[low], arr[high])
        else:
            return (arr[high], arr[low])

    else:
        mid = (low + high) // 2

        min1, max1 = find_min_max_dc(arr, low, mid)

        min2, max2 = find_min_max_dc(arr, mid + 1, high)

        final_min = min(min1, min2)
        final_max = max(max1, max2)

        return (final_min, final_max)

def find_min_max(arr):
    if not arr:
        return (None, None)
    return find_min_max_dc(arr, 0, len(arr) - 1)


data1 = [12, 45, 6, 89, 23, 7]
min_val, max_val = find_min_max(data1)
print(f"Масив: {data1}")
print(f"Результат: ({min_val}, {max_val})")

data2 = [-10, 5, 0, -50, 20]
min_val, max_val = find_min_max(data2)
print(f"\nМасив: {data2}")
print(f"Результат: ({min_val}, {max_val})")
