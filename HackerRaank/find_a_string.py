def count_substring(main_s,sub_s):
    count=0
    n=len(main_s)-len(sub_s)+1
    for i in range(n):
        if (sub_s==main_s[i:len(sub_s)+i]):
            count=count+1
    return count

main_s=input()
sub_s=input()
print(count_substring(main_s,sub_s))