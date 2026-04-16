def mergesort(array):
    if len(array) <= 1:
        return array
    
    mid = len(array) // 2

    left = mergesort(array[:mid])
    right = mergesort(array[mid:])

    return merge(left, right)

def merge(left, right):
    result = []
    i = 0
    j = 0
    while i < len(left) and j < len(right):
        if len(left[i]) < len(right[j]):
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    result.extend(left[i:])
    result.extend(right[j:])
    
    return result

array = ["elephant", "cat", "dog", "hippopotamus", "ant", "lion"]
print(mergesort(array))
