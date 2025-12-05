
#用1作为掩码
#但是我怎么知道有几位

def dec_to_bin(n):
    if n==0:
        return "0"
    binary=""
    while n>0:
        bit=n&1 #只能提取第一位
        binary=str(bit)+binary
        n= n>>1
    return binary

print(dec_to_bin(3))

class Polynomial:
    """
    The Polynomial class represents a mathematical polynomial.
    """

    def __init__(self, coefficients):
        """
        The initializer for the Polynomial class.

        :param list coefficients: The coefficients of the polynomial.
        """

        self.coefficients = coefficients

    def evaluate_at(self, x):
        """
        This function evaluates the polynomial at a given value of x.

        :param int x: The value of x.
        :return: The value of the polynomial at x.
        """

        # Please write your code here.
        self.x = x
        res = 0
        for i in range(len(self.coefficients)):
            res += self.coefficients[i] * self.x ** (len(self.coefficients) - i - 1)
        return res

    def __iadd__(self, other):
        """
        This function adds another Polynomial object to the current polynomial.

        :param Polynomial other: The other Polynomial object to add.
        :return: The current Polynomial object with the sum of the coefficients.
        """

        # Please write your code here.
        ori = len(self.coefficients)
        new = len(other.coefficients)
        new_co = []
        if ori > new:
            for i in range(ori-new):
                other.coefficients.insert(0,0)
        else:
            for i in range(new-ori):
                self.coefficients.insert(0,0)
        for i in range(ori):
            self.coefficients[i]+=other.coefficients[i]

        return self

    def __str__(self):
        """
        This function returns the string representation of the polynomial.

        :return: The string representation of the polynomial.
        """

        # Please write your code here.
        ans = ""
        for i in range(len(self.coefficients)):
            ans += str(self.coefficients[i]) + "x^" + str(len(self.coefficients) - i - 1) + " + "
        return ans[:-6]


def main():
    coefficients = [1, 2, 3, 4, 5]  # 1x^4 + 2x^3 + 3x^2 + 4x + 5
    poly = Polynomial(coefficients)
    assert poly.evaluate_at(2) == 57, "The polynomial should evaluate to 57."
    assert poly.evaluate_at(3) == 179, "The polynomial should evaluate to 179."
    assert str(poly) == "1x^4 + 2x^3 + 3x^2 + 4x^1 + 5", "The polynomial should be 1x^4 + 2x^3 + 3x^2 + 4x^1 + 5."

    coefficients = [4, 6, 8, 10]  # 4x^3 + 6x^2 + 8x^1 + 10
    poly2 = Polynomial(coefficients)
    assert str(poly2) == "4x^3 + 6x^2 + 8x^1 + 10", "The polynomial should be 4x^3 + 6x^2 + 8x^1 + 10."

    poly += poly2
    assert type(poly) == Polynomial, f"The result should be a Polynomial object but you returned {type(poly)}."
    assert str(poly) == "1x^4 + 6x^3 + 9x^2 + 12x^1 + 15", "The polynomial should be 1x^4 + 6x^3 + 9x^2 + 12x^1 + 15."

    print("All tests passed successfully!")


if __name__ == '__main__':
    main()


