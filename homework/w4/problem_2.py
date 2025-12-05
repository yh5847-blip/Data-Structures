
class Matrix:
    # TODO: Please write your code here
    def __init__(self,rows,cols):
        self._rows=rows
        self._cols=cols
        self.data=[[0]*self._cols for _ in range(self._rows)]

    def __add__(self, other):
        if other._rows != self._rows or self._cols != other._cols:
            raise IndexError ("Incompatible rows or cols length")

        new=Matrix(self._rows,self._cols)
        for x in range(self._rows):
            for y in range(self._cols):
                new.data[x][y] = self.data[x][y] + other.data[x][y]
        return new

    def __sub__(self, other):
        pass

    def __mul__(self, other):
       # C[i][j] = Σ(A[i][k] × B[k][j])，k from 0 to n-1

        if self._cols != other._rows:
            raise IndexError ("Incompatible")
        new=Matrix(self._rows, other._cols)
        for i in range(self._rows):
            for j in range(other._cols):
                sum=0
                for k in range(self._cols):
                    sum+=self.data[i][k]*other.data[k][j]
                new.data[i][j]=sum
        return new

    def __eq__(self, other):
        if not isinstance(other,Matrix):
            return False
        if self.data == other.data:
            return True
        else:
            return False

    def __str__(self):
        pass

    def transpose(self):
        new_data = [[0]*self._rows for _ in range(self._cols)]

        def recursion_helper(x,y):

            new_data[y][x]=self.data[x][y]

            if x==self._rows-1 and y==self._cols-1:
                return
            elif x!=self._rows-1 and y==self._cols-1:
                recursion_helper(x+1,0)
            elif y<self._cols-1:
                recursion_helper(x,y+1)
        recursion_helper(0,0)
        self.data= new_data
        self._rows, self._cols = self._cols, self._rows

    def determinant(self):
        pass

    def rank(self):
        pass

    def scale(self,scalar):
        pass

    def removeRow(self,row_index):
        pass

    def removeCol(self,col_index):
        pass



    def __truediv__(self, other):
        pass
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
    # Student tests for multiplication (*)
    #
    matrix1 = Matrix(2, 3)
    matrix1.data = [[1, 2, 3], [4, 5, 6]]

    matrix2 = Matrix(3, 2)
    matrix2.data = [[1, 2], [3, 4], [5, 6]]
    print((matrix1 * matrix2).data)
    print((matrix1 * matrix2).data == [[22, 28], [49, 64]])  # should print the boolean "True"


    # Student tests for equality (==)
    #
    matrix1 = Matrix(2, 3)
    matrix1.data = [[1, 1, 1], [1, 1, 1]]

    print(matrix1 == matrix1)  # should print the boolean "True"

    matrix2 = Matrix(2, 3)
    matrix2.data = [[2, 2, 2], [2, 2, 2]]

    print(matrix1 != matrix2)  # should print the boolean "True"


    # Student tests for transpose (m^T)
    #
    matrix1 = Matrix(2, 3)
    matrix1.data = [[1, 2, 3], [4, 5, 6]]

    matrix1.transpose()
    print(matrix1.data)
    print(matrix1.data == [[1, 4], [2, 5], [3, 6]])  # should print the boolean "True"

    matrix2 = Matrix(2, 2)
    matrix2.data = [[-1, -2], [-3, -4]]

    matrix2.transpose()
    print(matrix2.data)
    print(matrix2.data == [[-1, -3], [-2, -4]])  # should print the boolean "True"


if __name__ == '__main__':
    main()