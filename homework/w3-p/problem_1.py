def subsets(s):
    # TODO: Please write your code here
    res=[]
    def recursion_helper(path,i):
        if i==len(s):
            res.append(path[:])
            return
        #不选
        recursion_helper(path,i+1)
        path.append(s[i])
        #选
        recursion_helper(path,i+1)
        path.pop()
    recursion_helper([],0)
    return res


def main():
    print(subsets(["A", "B", "C"]))  # Should print:
    # [[], ['C'], ['B'], ['B', 'C'], ['A'], ['A', 'C'], ['A', 'B'], ['A', 'B', 'C']]

    print(subsets(["K", "L", "M", "Z"]))  # Should print:
    # [[], ['Z'], ['M'], ['M', 'Z'], ['L'], ['L', 'Z'], ['L', 'M'], ['L', 'M', 'Z'], ['K'], ['K', 'Z'], ['K', 'M'],
    # ['K', 'M', 'Z'], ['K', 'L'], ['K', 'L', 'Z'], ['K', 'L', 'M'], ['K', 'L', 'M', 'Z']]


if __name__ == '__main__':
    main()
