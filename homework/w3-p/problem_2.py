def knapsack_recursive(weights, values, capacity, n):
    # TODO: Please write your code here
    res=[]
    def recursion_helper(cur_val,cur_cap,i):
        if cur_cap>=capacity or i == n:
            return cur_val
        #不选
        best=recursion_helper(cur_val,cur_cap,i+1)
        #选的条件是够
        if weights[i] <= capacity-cur_cap:
            best2=recursion_helper(cur_val+values[i],cur_cap+weights[i],i+1)
            best=max(best,best2)
        return best
    return recursion_helper(0,0,0)





def main():
    weights, values = [1, 3, 4, 5], [1, 4, 5, 7]
    capacity, n = 7, len(weights)
    result = knapsack_recursive(weights, values, capacity, n)
    print(result)  # Should print: 9 because of weights four and five with value 5 and 7


if __name__ == '__main__':
    main()
