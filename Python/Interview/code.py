# list2 = [2, 4, 3, 5, 6, 7]
# output_list = [2,4,6,3,5,7]

def even_odd(nums)->list:
    
    ans=[]
    
    for i in nums:
        if i%2==0:
            ans.append(i)
    
    for i in nums:
        if i%2!=0:
            ans.append(i)
            
    return ans

# nums=[2, 4, 3, 5, 6, 7]
# print(even_odd(nums))            

string1 = "Python    Is   a  Good       Programming             Language"
# string1.strip()
# lst=[]
# for word in string1.lower():
#     lst.append(word)

# print(lst)
lst=[]
for char in string1.split():
    lst.append(char)
    # else:
    #     continue
print(" ".join(lst))




def freq_vowels(lst):
    vowels=['a','e','i','o','u']
    
    frq={}
    
    for char in lst:
        if char in vowels:
            frq[char]=frq.get(char,0)+1
    
    return frq

# print(freq_vowels(lst))
# print(string1)
            
        




