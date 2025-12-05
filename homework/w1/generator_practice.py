'''
好的 👍 我帮你设计一些关于 Python generator（生成器） 的题目，从入门到进阶，涵盖基础语法、应用场景和思考题。

⸻

🌱 入门题
	1.	基础生成器
写一个生成器函数 countdown(n)，从 n 倒数到 1，每次 yield 一个数。
	2.	奇数生成器
写一个生成器函数 odd_numbers(limit)，生成不超过 limit 的所有奇数。
	3.	斐波那契数列
用生成器实现无限斐波那契数列，并在主程序中打印前 10 个数字。

⸻

🌿 进阶题
	4.	无限循环生成器
写一个生成器函数 cycle_list(lst)，无限循环输出列表中的元素。
示例：list(itertools.islice(cycle_list([1,2,3]), 7)) → [1,2,3,1,2,3,1]
	5.	文件逐行生成器
写一个生成器函数 read_file_lines(filename)，每次 yield 文件中的一行，而不是一次性读取整个文件。
	6.	平方数生成器
写一个生成器表达式，生成前 100 个平方数，并用 sum() 求和。

⸻

🌳 高阶题
	7.	质数生成器
实现一个生成器 prime_generator()，能无限生成质数。提示：可以用埃拉托斯特尼筛法或试除法。
	8.	生成器组合
写两个生成器：
	•	evens() 生成偶数
	•	squares() 生成平方数
要求用 生成器管道 思想，把它们组合起来，只输出 偶数的平方数（例如：4, 16, 36…）。
	9.	双向通信生成器
写一个生成器 chatbot()，它可以接收外部 send() 过来的字符串并做出回应。例如：

c = chatbot()
next(c)
print(c.send("hello"))  # 输出: "Hi!"
print(c.send("bye"))    # 输出: "Goodbye!"


	10.	并发模拟（生成器版协程）
写两个生成器：
	•	task1() 每次输出 "A"
	•	task2() 每次输出 "B"
写一个调度器 scheduler(tasks)，交替执行它们，模拟协程效果。

⸻


'''
def countdown(n):
    for i in range(n,0,-1):
        yield i

def odd_numbers(limit):
    for i in range(1,limit+1):
        if i%2==1:
            yield i

def fibonacci():
    a,b=0,1
    while True:
        yield a
        a,b=b,a+b

def cycle_list(lst):
    count=0
    while True:
        yield lst[count]
        count+=1
        if count==len(lst)-1: #或取模循环 count=(count+1)%len(lst)
            count=0

def read_file_lines(filename):

    for line in filename:
        yield line.strip()

#generator expression
# (expression for item in iterable if condition)

def sq_and_sum():
    squares= (i*i for i in range(100))
    sum_=sum(squares) #是一个for循环求和，隐式调用__iter__(), __next__()
    return sum_

def prime_generator():
    # prime number的简单算法
    now=2
    while True:
        count=2
        is_prime = True #在未进循环/之前
        while count<=int(now**(1/2)):
            if now%count==0:
                is_prime=False
                break
            count+=1
        if is_prime:
            yield now
        now+=1


prime=prime_generator()
print(next(prime),next(prime),next(prime),next(prime),next(prime),next(prime))


def mix():
    def evens():
        n=1
        while True:
            if n%2==0:
                yield n
            n+=1

    def squares(seq):
        for i in seq:
            yield i*i
    even_out=evens()
    square_out=squares(even_out)
    return square_out
mix_=mix()
print(next(mix_),next(mix_))

def chatbot():
    while True:
        text = yield "start" #???
        if text == "hello":
            yield "Hi!"
        elif text == "bye":
            yield "Goodbye!"
        else:
            yield "I don't understand, sorry."

c=chatbot()
print(next(c)) #走到text = yield "start"
print(next(c)) #进判断，相当于c.send(None),text=None
print(c.send("hello"))#这里之前停在Idon't understand，这个yield不接受量，直接进入下一轮循环
print(c.send("hello")) #text=hello

#
def task(name):
    for i in range(3):
        print (f"task{name} step {i}")
        yield

def scheduler(tasks):
    while tasks:#当还有任务时
        task=tasks.pop(0) #pop队首！
        try:
            next(task)
            tasks.append(task) #执行一步加在后面，让还没执行的成为第一个
        except StopIteration:
            pass
t1=task("A")
t2=task("B")
scheduler([t1,t2])
