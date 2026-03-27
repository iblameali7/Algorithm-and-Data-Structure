def max_array(arr, n):
    if n == 1:
        return arr[0]
    return max(arr[n-1], max_array(arr, n-1))

arr = [4, 9, 1, 7, 3]
print(max_array(arr, len(arr)))

#Time complexity: O(n) where n is the length of the array
#Space complexity: O(n) due to recursive call stack