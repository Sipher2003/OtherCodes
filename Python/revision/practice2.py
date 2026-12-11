# print("Hello world")

nums=[5,3,4,1,2]

def find_sec_largest(nums)->int:
    
    
    
    return 0

def find_duplicate_nums(nums)->list:
    map={}
    ans=[]
    
    for num in nums:
        map[num]=map.get(num,0)+1
    
    for k,v in map.items():
        if v>1:
            ans.append(k)
    print(map)
    return ans        

# arr=[1,1,2,4,4,4,5,6,6,6,6]
# print(find_duplicate_nums(arr))

def freq_of_each_char(name)->dict:
    frq={}
    
    for n in name:
        frq[n]=frq.get(n,0)+1
    
    return frq


# name="kaustubh"            
# print(freq_of_each_char(name=name))

def frst_non_rep_char(s)->str | None:
    frq={}
    
    for char in s :
        frq[char]=frq.get(char,0)+1
    
    for k,v in frq.items():
        if v==1:
            return k
        
    return None


# name="kaakan"
# print(frst_non_rep_char(name))

def comm_bet_two_lsts(nums,nums2):
    dups=set()
    ans=[]
    
    for num in nums:
        dups.add(num)
        
    for n in nums2:
        if n in dups:
            ans.append(n)
    
    return ans

# n=[1,2,3,4,5,6]
# n2=[4,5,7,8,11]
# print(comm_bet_two_lsts(n,n2))

def chk_anagram(s1,s2)->bool:
    m1={}
    m2={}
       
    for s in s1:
        m1[s]=m1.get(s,0)+1
    
    for s in s2:
        m2[s]=m2.get(s,0)+1
        
    return m1==m2

# s1="jar"
# s2="arjd"
# print(chk_anagram(s1,s2))

def val_palindrome(s1)->bool:
    temp=s1
    l=0
    r=len(s1)-1
    
    s1=list(s1)
    
    while l<r:
        tmp=s1[l]
        s1[l]=s1[r]
        s1[r]=tmp
        l+=1
        r-=1
    
    return "".join(s1)==temp
        
    
# s1="malayalam"
# print(val_palindrome(s1))

def most_frq_elem(nums)->int:
    frq={}
    
    for n in nums:
        frq[n]=frq.get(n,0)+1
        
    maxval=float("-inf")
    maxkey=None
    
    for k,v in frq.items():
        if v>maxval:
            maxval=v
            maxkey=k
            
    return maxkey


# nums=[1,1,1,1,2,3]
# print(most_frq_elem(nums=nums))

# def second_largest_elem(nums):
#     unique=set(nums)
    
#     if len(unique)<2:
#         return next(iter(unique))
    
#     unique.remove(max(unique))
#     return max(unique)

# print(second_largest_elem([1]))

def bin_srch(nums,t):
    s=0
    e=len(nums)-1
    
    while s<=e:
        m=s+(e-s)//2
        
        if t<nums[m]:
            e=m-1
        elif t>nums[m]:
            s=m+1
        else:
            return m
        return -1

# nums=[1,2,3,4,5]
# print(bin_srch(nums,6))

def bub_sort(nums):
    
    for i in range(0,len(nums)):
        for j in range(1,len(nums)-i):
            if nums[j]<nums[j-1]:
                temp=nums[j]
                nums[j]=nums[j-1]
                nums[j-1]=temp

# nums=[2,1,4,3,5,7,6]
# bub_sort(nums=nums)
# print(nums)
            
matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

for r in matrix:
    sum=0
    for i in r:
        sum+=i
        print(sum, end=" ")
    print()
