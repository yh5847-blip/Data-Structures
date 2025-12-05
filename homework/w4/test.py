class Matrix:
    # TODO: Please write your code here
    def __init__(self,rows,cols):
        self._rows=rows
        self._cols=cols
        self.data= [[1]*self._cols for _ in range(self._rows)]

    def __str__(self):
        out = ''
        for r in range(self._rows):
            for c in range(self._cols):
                out= out + f'{self.data[r][c]} '
            out = out[:-1] + '\n'
        return out[:-1]
    def transpose(self):
        #recursive
        new_data= [[1]*self._rows for _ in range(self._cols)]
        def helper(x,y):
            if x==self._rows:
                return
            new_data[y][x]=self.data[x][y]
            if y==self._cols-1:
                helper(x+1,0)
            else:
                helper(x,y+1)
        helper(0,0)
        self.data=new_data
        return self

matrix1 = Matrix(2, 3)
matrix1.data = [[1, 2, 3], [4, 5, 6]]

matrix1.transpose()
print(matrix1.data)
print(matrix1.data == [[1, 4], [2, 5], [3, 6]])  # should print the boolean "True"

matrix2 = Matrix(2, 2)
matrix2.data = [[-1, -2], [-3, -4]]

matrix2.transpose()
print(matrix2.data == [[-1, -3], [-2, -4]])  # should print the boolean "True"
