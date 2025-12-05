def expression(numbers):
    # TODO: Please write your code here
    operation="-+*"
    res=[]
    def recursion_helper(i,path):
        if i==len(numbers)-1:
            path.append(str(numbers[i]))
            res.append("".join(path))
            path.pop() #全pop掉
            return
        for op in operation:
            path.append(str(numbers[i]))
            path.append(op)
            recursion_helper(i+1,path)
            path.pop()
            path.pop()
    recursion_helper(0,[])
    return res



def main():
    print(expression([1, 2, 3]))  # Should print: ['1-2*3', '1+2+3', '1-2-3', '1*2*3', '1-2+3', '1+2*3', '1+2-3', '1*2+3', '1*2-3']
    print(expression([8, 9]))  # Should print: ['8+9', '8*9', '8-9']


if __name__ == '__main__':
    main()
