def find_nearest_temperature(sorted_temps, target_temp):
    # TODO: Please write your code here
    # sorted_temps & time complexity O(log n) -> binary search
    #space complexity O(1)
    left=0
    right=len(sorted_temps)-1
    while left<=right:
        mid = (left+right)//2
        if sorted_temps[mid]> target_temp:
            right=mid-1
        elif sorted_temps[mid]<target_temp:
            left=mid+1
        else:
            return mid
    nearest_bigger = sorted_temps[left]
    nearest_smaller = sorted_temps[left-1]
    if nearest_bigger-target_temp < target_temp - nearest_smaller:
        return nearest_bigger
    else:
        return nearest_smaller


# Do not change or remove the code below this point
def main():
    sorted_temps = [-20, -15, -5, 3, 8, 12, 30, 45, 50, 60]
    target_temp = 7
    nearest = find_nearest_temperature(sorted_temps, target_temp)
    print(nearest)  # Should print 8


if __name__ == "__main__":
    main()
