def findMedianSortedArrays(nums1, nums2):
    # TODO: Please write your code here
    #O(log(m+n))
    #find the median = find the kth smallest
    def find_kth(k,start1,start2):
        if start1>=len(nums1):
            return nums2[start2+k-1]
        if start2>=len(nums2):
            return nums1[start1+k-1]

        if k==1:
            if nums1[start1]<nums2[start2]:
                return nums1[start1]
            else:
                return nums2[start2]

        nums1_mid=start1+k//2-1
        nums2_mid=start2+k//2-1

        if nums1_mid>=len(nums1):
            nums1_val=float("inf")
        else:
            nums1_val=nums1[nums1_mid]

        if nums2_mid>=len(nums2):
            nums2_val=float("inf")
        else:
            nums2_val=nums2[nums2_mid]

        if nums1_val<nums2_val:
            return find_kth(k-k//2,nums1_mid+1,start2)
        else:
            return find_kth(k-k//2,start1,nums2_mid+1)





    m=len(nums1)
    n=len(nums2)
    t=m+n
    if t % 2 ==1: #odd
        return find_kth(t//2+1,0,0)
    else: #even (two middle numbers)/2
        left=find_kth(t//2,0,0)
        right=find_kth(t//2+1,0,0)
        return (left+right)/2







# Do not change or remove the code below this point
def main():
    # Example 1
    nums1 = [1, 3, 5, 7]
    nums2 = [2]
    result = findMedianSortedArrays(nums1, nums2)
    print(result)  # Should print 3

    # Example 2
    nums1 = [1, 2]
    nums2 = [4, 5]
    result = findMedianSortedArrays(nums1, nums2)
    print(result)  # Median is (2 + 4) / 2 = 3.0
    # Should print 3


if __name__ == '__main__':
    main()
