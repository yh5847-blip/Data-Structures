
def product_checker(A, B, m):
    # TODO: Please write your code here
    # for loop+ binary search

    def binary_search(lst,target):
        left = 0
        right = len(lst) - 1
        while left <= right:
            mid = (left + right) // 2
            if lst[mid] == target:
                return True
            elif lst[mid] < target:
                left = mid+1
            else:
                right = mid-1
        return False

    res=[]
    setA = set(A)
    for i in setA:
    #在 B 中用binary search找
        if m % i !=0:
            continue #
        else:
            target=m//i
            if binary_search(B,target):

                res.append((i,target))
    return res









# Do not change or remove the code below this point
def main():
    A = [2, 4, 5, 6, 8, 10, 12]
    B = [1, 2, 4, 9, 10, 20]
    print(product_checker(A, B, 40))  # Should print [(2, 20), (4, 10), (10, 4)]

    A = [4, 5, 6, 20]
    B = [1, 2, 4, 10]
    print(product_checker(A, B, 100))  # Should print: []

    A = [1, 2, 2, 3, 5]
    B = [1, 5, 50, 50, 100]
    print(product_checker(A, B, 100))  # Should print: [(1, 100), (2, 50)]


if __name__ == '__main__':
    main()
