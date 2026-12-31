# 4. Median of Two Sorted Arrays
# Binary search the smaller array for the partition where every left value <= every right value.
# i and j are the last indices in the left half, so j = half - i - 2.
# Time O(log(min(m, n))). Space O(1).


def findMedianSortedArrays(nums1, nums2):
    A, B = nums1, nums2
    total = len(A) + len(B)
    half = total // 2
    if len(B) < len(A):
        A, B = B, A

    l, r = 0, len(A) - 1
    while True:
        i = (l + r) // 2
        j = half - i - 2

        Aleft = A[i] if i >= 0 else float("-inf")
        Aright = A[i + 1] if i + 1 < len(A) else float("inf")
        Bleft = B[j] if j >= 0 else float("-inf")
        Bright = B[j + 1] if j + 1 < len(B) else float("inf")

        if Aleft <= Bright and Bleft <= Aright:
            if total % 2:
                return min(Aright, Bright)
            return (max(Aleft, Bleft) + min(Aright, Bright)) / 2
        elif Aleft > Bright:
            r = i - 1
        else:
            l = i + 1


print(findMedianSortedArrays([1, 3], [2]))      # 2, odd total
print(findMedianSortedArrays([1, 2], [3, 4]))   # 2.5, even total
print(findMedianSortedArrays([], [1]))          # 1, one array is empty
