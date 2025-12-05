def find_unique_pair(seq,p):
    res=[]
    def binary_search(nums,target):
        left=0
        right=len(nums)-1
        while left<=right:
            mid=(left+right)//2
            if nums[mid] == target:
                return True
            elif nums[mid] > target:
                right=mid-1
            else:
                left=mid+1
        return False

    for i in range(int(len(seq)*0.5)+1): #一半即可
        if seq[i] != seq[i+1]:
            if p% seq[i]==0:
                wanted=p//seq[i] #保证整数？
                if binary_search(seq,wanted):
                    res.append((seq[i],wanted))
    return res


print(find_unique_pair([1,1,2,2,3,4,6,9,10],12))

#看一下sort的动画过程！看一下递归怎么递归的！
def merge(a,b):
    pointa=0
    pointb=0
    c=[]
    while pointa<len(a) and pointb<len(b):
        if a[pointa]<b[pointb]:
            c.append(a[pointa])
            pointa+=1
        else:
            c.append(b[pointb])
            pointb+=1

    while pointa<len(a):
        c.append(a[pointa])
        pointa+=1

    while pointb<len(b):
        c.append(b[pointb])
        pointb+=1

    return c
def merge_sort(nums):
    if len(nums)<=1:
        return nums
    mid=len(nums)//2
    left=nums[:mid]
    right=nums[mid:]
    left=merge_sort(left)
    right=merge_sort(right)
    return merge(left,right)

print(merge_sort([2,1,6,4,7]))