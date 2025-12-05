def lengthOfLongestSubstring(s):
    # TODO: Please write your code here
    #O(n)!! can't use for+in
    rec={}
    left=0
    ans=0
    if not s:
        return 0

    for i in s: # the right pointer
        if i not in rec:
            rec[i]=0
    for i in range(len(s)):
        rec[s[i]]+=1
        while rec[s[i]]>1: #make sure every char only appears once
            rec[s[left]]-=1 #move the left pointer to right a char
            left+=1 #must first change the rec then left+=1
        ans= max(ans, i -left+1)
    return ans



# Do not change or remove the code below this point
def main():
    s = "abcabcbb"
    res = lengthOfLongestSubstring(s)
    print(res)  # Output: 3, Length of the substring “abc”

    # Example 2
    s = "bbbbb"
    res = lengthOfLongestSubstring(s)
    print(res)  # Output: 1, Length of the substring “b”


if __name__ == '__main__':
    main()
