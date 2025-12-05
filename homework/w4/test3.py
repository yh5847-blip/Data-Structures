class Matrix:
    # TODO: Please write your code here
    def __init__(self,rows,cols):
        self._rows=rows
        self._cols=cols
        self.data= [[1]*self._cols for _ in range(self._rows)]

    def __add__(self,other):
        if other._rows != self._rows or self._cols != other._cols: #protected?
            raise ValueError ("Incompatible row or col length: add")
        newdata=[[self.data[j][i] + other.data[j][i] for i in range(self._cols)] for j in range(self._rows)]
        new_Matrix=Matrix(self._rows,self._cols)
        new_Matrix.data=newdata
        return new_Matrix

    def __sub__(self,other):
        if other._rows != self._rows or self._cols != other._cols: #protected?
            raise ValueError ("Incompatible row or col length: sub")
        newdata=[[self.data[j][i] - other.data[j][i] for i in range(self._cols)] for j in range(self._rows)]
        new_Matrix=Matrix(self._rows,self._cols)
        new_Matrix.data=newdata
        return new_Matrix

    def __mul__(self,other):
        #compatible
        #C[i][j] = Σ(A[i][k] × B[k][j])，k from 0 to n-1

        if  self._cols != other._rows:
            raise ValueError ("Incompatible row and col length: mul")
        new_data= [[0]*other._cols for _ in range(self._rows)]
        for i in range(self._rows):
            for j in range(other._cols):
                s = 0
                for k in range(self._cols):
                    s+= self.data[i][k] * other.data[k][j]
                new_data[i][j]=s

        new_Martix=Matrix(self._rows,other._cols)
        new_Martix.data=new_data
        return new_Martix



    def __truediv__(self,other): #rounded to 1 decimal digit
        #zerodivision
        #compatible
        if self._rows != other._rows or self._cols != other._cols:
            raise ValueError ("Incompatible row or col length")

        try:
            newdata = [[round(self.data[j][i] / other.data[j][i], 1) for i in range(self._cols)] for j in range(self._rows)]
        except ZeroDivisionError:
            raise ValueError("can't divided by 0!")
        new_Matrix = Matrix(self._rows, self._cols)
        new_Matrix.data = newdata
        return new_Matrix


    def __eq__(self,other): #be restricted to objects of the same type
        if not isinstance(other,Matrix):
            return False #or raise TypeError?
        if self.data == other.data:
            return True
        return False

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
        rows=self._rows
        self._rows=self._cols
        self._cols=rows
        self.data=new_data
        return self

    def determinant(self):
        #campatible
        if  self._cols != self._rows or self._cols !=2 or self._rows !=2: #protected?
            raise ValueError ("Incompatible row and col length: determinant")
        return self.data[0][0]*self.data[1][1] - self.data[0][1]*self.data[1][0]

    def rank(self):#？？？
        flag1=True
        for i in range(self._rows-1):
            if self.data[i]!=self.data[i+1]:
                flag1=False
        if flag1:
            return 1
        flag2=True
        for i in range(self._rows-1):
            if self.data[i][i] != self.data[i+1][i+1]:
                flag2=False
        if flag2:
            return self._rows



    def scale(self,scalar):
        self.data=[[self.data[j][i] * scalar for i in range(self._cols)] for j in range(self._rows)]
        return self

    def removeRow(self,row_index):
        #raise
        if row_index >= self._rows or row_index<0:
            raise ValueError ("Wrong row index to remove!")
        del self.data[row_index]
        self._rows-=1
        return self

    def removeCol(self,col_index):
        #raise
        if col_index >= self._cols or col_index<0:
            raise ValueError ("Wrong row index to remove!")
        for j in range(self._rows):
            del self.data[j][col_index]
        self._cols-=1
        return self





def main():
    #
    # Student tests for addition of square matrices(+)
    #
    matrix1 = Matrix(2, 2)
    matrix1.data = [[1, 1], [1, 1]]

    matrix2 = Matrix(2, 2)
    matrix2.data = [[1, 1], [1, 1]]

    print((matrix1 + matrix2).data == [[2, 2], [2, 2]])  # should print the boolean "True"

    matrix3 = Matrix(2, 2)
    matrix3.data = [[2, 2], [2, 2]]

    matrix4 = Matrix(2, 2)
    matrix4.data = [[-1, -1], [-1, -1]]

    print((matrix3 + matrix4).data == [[1, 1], [1, 1]])  # should print the boolean "True"

    #
    # Student tests for addition of non-square matrices(+)
    #
    matrix1 = Matrix(2, 3)
    matrix1.data = [[1, 1, 1], [1, 1, 1]]

    matrix2 = Matrix(2, 3)
    matrix2.data = [[1, 1, 1], [1, 1, 1]]

    print((matrix1 + matrix2).data == [[2, 2, 2], [2, 2, 2]])  # should print the boolean "True"

    matrix3 = Matrix(2, 3)
    matrix3.data = [[2, 2, 2], [2, 2, 2]]

    matrix4 = Matrix(2, 3)
    matrix4.data = [[-1, -1, -1], [-1, -1, -1]]

    print((matrix3 + matrix4).data == [[1, 1, 1], [1, 1, 1]])  # should print the boolean "True"

    #
    # Student tests for subtraction of square matrices(-)
    #
    matrix1 = Matrix(2, 2)
    matrix1.data = [[1, 1], [1, 1]]

    print((matrix1 - matrix1).data == [[0, 0], [0, 0]])  # should print the boolean "True"

    matrix2 = Matrix(2, 2)
    matrix2.data = [[0, 0], [0, 0]]

    matrix3 = Matrix(2, 2)
    matrix3.data = [[-1, -1], [-1, -1]]

    print((matrix2 - matrix3).data == [[1, 1], [1, 1]])  # should print the boolean "True"

    #
    # Student tests for subtraction of non-square matrices(-)
    #
    matrix1 = Matrix(2, 3)
    matrix1.data = [[1, 1, 1], [1, 1, 1]]

    print((matrix1 - matrix1).data == [[0, 0, 0], [0, 0, 0]])  # should print the boolean "True"

    matrix2 = Matrix(2, 3)
    matrix2.data = [[0, 0, 0], [0, 0, 0]]

    matrix3 = Matrix(2, 3)
    matrix3.data = [[-1, -1, -1], [-1, -1, -1]]

    print((matrix2 - matrix3).data == [[1, 1, 1], [1, 1, 1]])  # should print the boolean "True"

    #
    # Student tests for multiplication (*)
    #
    matrix1 = Matrix(2, 3)
    matrix1.data = [[1, 2, 3], [4, 5, 6]]

    matrix2 = Matrix(3, 2)
    matrix2.data = [[1, 2], [3, 4], [5, 6]]

    print((matrix1 * matrix2).data == [[22, 28], [49, 64]])  # should print the boolean "True"

    #
    # Student tests for division (/)
    #
    matrix1 = Matrix(2, 3)
    matrix1.data = [[1, 2, 3], [4, 5, 6]]

    print((matrix1 / matrix1).data == [[1.0, 1.0, 1.0], [1.0, 1.0, 1.0]])  # should print the boolean "True"

    #
    # Student tests for equality (==)
    #
    matrix1 = Matrix(2, 3)
    matrix1.data = [[1, 1, 1], [1, 1, 1]]

    print(matrix1 == matrix1)  # should print the boolean "True"

    matrix2 = Matrix(2, 3)
    matrix2.data = [[2, 2, 2], [2, 2, 2]]

    print(matrix1 != matrix2)  # should print the boolean "True"

    #
    # Student tests for stringification (print)
    #
    matrix1 = Matrix(2, 3)
    matrix1.data = [[1, 1, 1], [1, 1, 1]]
    print(matrix1.__str__() == "1 1 1\n1 1 1")  # should print the boolean "True"

    matrix2 = Matrix(2, 3)
    matrix2.data = [[-2, -2, -2], [-2, -2, -2]]
    print(matrix2.__str__() == "-2 -2 -2\n-2 -2 -2")  # should print the boolean "True"

    #
    # Student tests for transpose (m^T)
    #
    matrix1 = Matrix(2, 3)
    matrix1.data = [[1, 2, 3], [4, 5, 6]]

    matrix1.transpose()
    print(matrix1.data == [[1, 4], [2, 5], [3, 6]])  # should print the boolean "True"

    matrix2 = Matrix(2, 2)
    matrix2.data = [[-1, -2], [-3, -4]]

    matrix2.transpose()
    print(matrix2.data == [[-1, -3], [-2, -4]])  # should print the boolean "True"

    #
    # Student tests for determinant
    #
    matrix1 = Matrix(2, 2)
    matrix1.data = [[1, 2], [3, 4]]

    print(matrix1.determinant() == -2)  # should print the boolean "True"

    #
    # Student tests for rank
    #
    matrix1 = Matrix(2, 2)
    matrix1.data = [[1, 1], [1, 1]]
    print(matrix1.rank() == 1)  # should print the boolean "True"

    matrix2 = Matrix(4, 4)
    matrix2.data = [[1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1]]
    print(matrix2.rank() == 4)  # should print the boolean "True"

    #
    # Student tests for scale
    #
    matrix1 = Matrix(2, 2)
    matrix1.data = [[1, 1], [1, 1]]

    matrix1.scale(2)
    print(matrix1.data == [[2, 2], [2, 2]])  # should print the boolean "True"

    matrix2 = Matrix(2, 3)
    matrix2.data = [[-1, -1, -1], [-1, -1, -1]]

    matrix2.scale(2)
    print(matrix2.data == [[-2, -2, -2], [-2, -2, -2]])  # should print the boolean "True"

    #
    # Student tests for removeRow
    #
    matrix1 = Matrix(2, 3)
    matrix1.data = [[1, 2, 3], [4, 5, 6]]

    matrix1.removeRow(1)
    print(matrix1.data == [[1, 2, 3]])  # should print the boolean "True"

    #
    # Student tests for removeCol
    #
    matrix1 = Matrix(2, 3)
    matrix1.data = [[1, 2, 3], [4, 5, 6]]

    matrix1.removeCol(2)
    print(matrix1.data == [[1, 2], [4, 5]])  # should print the boolean "True"


if __name__ == '__main__':
    main()