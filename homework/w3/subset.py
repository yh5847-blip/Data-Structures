from lecture2.sort import binary_search

s=['a','b','c']

def subset(path,pos):
    if pos==len(s):
        res.append(path)
        return
    subset(path+[s[pos]],pos+1)
    subset(path,pos+1)

res=[]
subset([],0)
print(res)
print(chr(111))

def f(n):
    if n > 0:
        print(n, end=" ")
        f(n - 1)
        print(n, end=" ")

f(3)

import copy


def show_team(names, team_size):
    help_show_team(names, team_size, [], 0)


def help_show_team(names, team_size, result_list, position):
    """
    # Base case 1: we get enough persons in the result_list.
    # Base case 2: we have checked all the players.

    # Create two branches
    # Branch 1 add current person to result_list
    # Branch 2 does not add current person to result_list(copy)
    # Move on to the next person

    :param names: List[String] -- list of players
    :param team_size: Int -- choose how many players
    :param result_list: List[String] -- Additional list parameter for recursion
    :param position: Int -- Additional index parameter for recursion
    :return: None, nothing to return
    """

    # Please write your code here.
    d=team_size-len(result_list)
    if len(result_list) == team_size:
        print(result_list[:])
        return
    if len(names)-position-1>d:
        help_show_team(names,team_size,result_list,position+1)
    help_show_team(names,team_size,result_list+[names[position]],position+1)


def main():
    players = ["Dey", "Ruowen", "Josh", "Kinder", "Mario", "Rock", "LOL"]
    show_team(players, 2)


if __name__ == "__main__":
    main()
s='a'
print(s.isalnum())

def compare_vowels_consonants(s):
    n=len(s)
    def count(i,v,c):
        if i==n:
            if v>c:
                return "vowels"
            elif v<c:
                return "consonants"
            else:
                return "equal"
        if s[i].isalpha():
            if s[i] in "aeiouAEIOU":
                return count(i+1,v+1,c)
            else:
                return count(i+1,v,c+1)

        return count(i+1,v,c)

    return count(0,0,0)


print(compare_vowels_consonants("Hello World!"))
# 输出: "consonants" （H,l,l,W,r,l,d 是辅音，e,o 是元音；忽略空格和标点）

print(compare_vowels_consonants("AI is great!"))
# 输出: "vowels" （A,I,i,e,a 是元音，s,g,r,t 是辅音）

print(compare_vowels_consonants("PyThOn"))
# 输出: "consonants" （元音：O，辅音：P,y,T,h,n → 各2个）

def LinerSum(A,n):
    if n==1:
        return A[0]
    return LinerSum(A,n-1)+A[n-1]
#n个数，所以传进去的index是n-1

A=[1,2,3]
print(LinerSum(A,1))

def reverse(A,i,j):
    if i>=j:
        return
    A[i],A[j-1]=A[j-1],A[i] #只能list！
    reverse(A,i+1,j-1)

A=['a','b','c','d']
reverse(A,0,len(A))
print(A)

def recursive_squaring(x,i):
    if i ==0:
        return 1

    if i%2 == 1:
        return x*(recursive_squaring(x,(i-1)//2)**2)
    else:
        return (recursive_squaring(x,(i//2)))**2

print(recursive_squaring(3,5))

def BinarySum(A,i,n):
    if n==1:
        return A[i]
    mid=n//2
    return BinarySum(A, i, mid) + BinarySum(A, i + mid, n-mid)
    # return BinarySum(A,i,n//2)+BinarySum(A,i+n//2,n//2) #这样两部分加和不一定为n！奇数向下取整
print(BinarySum([1,2,3,4],0,4))

def fib(k):
    if k == 1:
        return (1,0)
    cur,pre=fib(k-1)
    return (cur+pre,cur)
print(fib(5))

cnt=0
n=12
while 2**cnt<=n:
    cnt+=1
m=cnt-1
path=[]

def find2(cur,m):
    if cur==0:
        return path[:]

    if m<0:
        return False
    end1=find2(cur,m-1)
    if end1:
        return end1
    path.append(m)
    end2=find2(cur-2**m,m-1)
    path.pop()

    if end2:
        return end2

print(find2(12,m))


def add(s):
    if len(s)<=3:
        return s
    res=[]
    n=len(s)
    def dfs(pos):
        if pos ==n:
            if pos%3==0: #去掉最后的,
                res.pop()
            return
        res.append(s[pos])
        if (pos+1)%3 ==0:
            res.append(",")
        dfs(pos+1)
    dfs(0)
    return "".join(res)

print(add('125354522'))

def f4(n, s=""):
    if n > 0:
        s += str(n)
        f4(n - 1, s)
        print(s, end=" ")
        f4(n - 1, s)
f4(3)
print("\n")

def f5(n, path=""):
    if n > 0:
        path += str(n)
        f5(n - 1, path)
        print(path, end=" | ")
        f5(n - 2, path)

f5(4)

def f6(n, prefix=">"):
    if n > 0:
        print(prefix, end="")
        f6(n - 1, prefix + ">")
        print(n, end=" ")
        f6(n - 1, prefix + "<")
f6(3)

def f5(a, b):
    if a > 0 and b > 0:
        f5(a - 1, b)
        print(f"{a},{b}", end=" | ")
        f5(a, b - 1)
f5(2,2)

def f6(n):
    if n > 0:
        if n % 2 == 0:
            f6(n - 1)
            print(n, end=" ")
            f6(n - 2)
        else:
            f6(n - 2)
            print(n, end=" ")
            f6(n - 1)
f6(4)

print('\n')
def f7(n):
    if n > 0:
        f7(n - 1)
        print(n, end=" ")
        f7(n - 1)
        print(n * 2, end=" ")
        f7(n - 1)
f7(2)

def f8(s):
    if len(s) > 0:
        f8(s[1:])
        print(s[0], end=" ")
        f8(s[1:])

f8('abc')

def f9(s, prefix=""):
    if len(s) > 0:
        f9(s[1:], prefix + s[0])
        print(prefix + s[0], end=" | ")
        f9(s[1:], prefix)
f9('ab')
print('\n')
def f10(n):
    if n > 0:
        f10(n - 1)
        f10(n - 2)
        print(n, end=" ")
        f10(n - 1)
        f10(n - 2)
f10(3)

path=[]
s=''
def dashSep(pos):
    if not s:
        return s
    if pos==len(s)-1:
        path.append(s[pos])
        return "".join(path)
    path.append(s[pos])
    path.append('-')
    return dashSep(pos+1)
print(dashSep(0))


def permute(nums):
    if len(nums) == 1:
        return [nums.copy()]

    result = []
    for i in range(len(nums)):
        n = nums.pop(0)  # ✅ 改成 pop(i)
        perms = permute(nums)
        for perm in perms:
            perm.append(n)
        result.extend(perms)
        nums.insert(i, n)  # ✅ 相应地改成 insert(i, n)
    return result
print(permute([1,2,3]))

def fib(n):
    if n==1:
        return (1,0)
    now,pre=fib(n-1)
    return now+pre,now
