def flip_bit(num, bit_position):
    # TODO: Please write your code here
    #use bitwise operator & to translate decimal to binary
    return (1<<bit_position)^num #decimal numbers actually works as binary ones




# Do not change or remove the code below this point
def main():
    print(flip_bit(8, 1))  # Expected Output: 10
    print(flip_bit(10, 1))  # Expected Output: 8



if __name__ == "__main__":
    main()
