#  1.String reverse 

def string_reverse(text):

    # method 1 : using reverse function
    reverse1 = ""
    for char in reversed(text) :
        reverse1 += char

    # method 2 : using slicing 
    reverse2 = text[::-1]

    # method 3 : prepending character 
    reverse3 = ""
    for char in text :
        reverse3 = char + reverse3

    # method 4 : indexing from back 
    lst = []
    reverse4 = ""
    for i in range(len(text) -1 , -1 , -1) :
        lst.append(text[i])
        
    reverse4 = "".join(lst)

    return (f"{reverse1} \n {reverse2} \n {reverse3} \n {reverse4}")

print(string_reverse("mahadev"))  

# ---------------------------------------------------------------------------- #

# 2. Palindrome check (case aur spaces ignore karke)

def palindrome(text):
    # remove space and uppercase
    text = text.lower().replace(" ","")

    # labels
    lst = ["Palindrome","Not palindrome"]

    # method 1 : using reverse function
    reverse1 = ""
    output1 = ""
    for char in reversed(text) :
        reverse1 += char
    if reverse1 == text :
        output1 = lst[0]
    else :
        output1 = lst[1]

    # method 2 : using slicing 
    reverse2 = text[::-1]
    output2 = ""
    if reverse2 == text :
        output2 = lst[0]
    else :
        output2 = lst[1]

    # method 3 : prepending character 
    reverse3 = ""
    output3 = ""
    for char in text :
        reverse3 = char + reverse3
    if reverse3 == text :
        output3 = lst[0]
    else :
        output3 = lst[1]

    # method 4 : indexing from back 
    lst1 = []
    reverse4 = ""
    output4 = ""
    for i in range(len(text) -1 , -1 , -1) :
        lst1.append(text[i])  
    reverse4 = "".join(lst1)
    if reverse4 == text :
        output4 = lst[0]
    else :
        output4 = lst[1]

    return (f"{output1} \n {output2} \n {output3} \n {output4}")

print(palindrome("mam")) 

# ------------------------------------------------------------------------- #

# 3. Two strings are anagrams 
from collections import Counter

def anagram(str1 , str2):

    # remove space and upper case 
    str1 = str1.lower().replace(" ","")
    str2 = str2.lower().replace(" ","")

    # labels 
    lst = ["Anagram","Not Anagram"]

    # method 1 : using sorted
    output1 = ""
    if sorted(str1) == sorted(str2):
        output1 = lst[0]
    else :
        output1 = lst[1] 

    # method 2 : using Counter 
    output2 = ""
    if Counter(str1) == Counter(str2):
        output2 = lst[0]
    else :
        output2 = lst[1]

    # method 3 : using dictionary
    output3 = ""
    dic1 = {}
    dic2 = {}
    for i in str1 :
        dic1[i] = dic1.get(i,0)+1
    for j in str2:
        dic2[j] = dic2.get(j,0)+1

    if dic1 == dic2 :
        output3 = lst[0]
    else :
        output3 = lst[1]

    # method 4 : len function 
    output4 = ""
    if len(str1) == len(str2):
        output4 = lst[0]
    else :
        output4 = lst[1]

    return f"{output1} \n {output2} \n {output3} \n {output4}"

print(anagram("mahadev","fwhbda"))


# ----------------------------------------------------------------

# 4. non-repeating character

def Non_repeating(word):

    # method 1 : using dictionary
    dic = {}
    output1 = ""
    for char in word :
        dic[char] = dic.get(char,0)+1

    for char in word :
        if dic[char] == 1:
            output1 = char
            break

    # method 2 : using counter 
    output2 = ""
    dic2 = Counter(word)
    for char in word:
        if dic2[char] == 1 :
            output2 = char
            break

    # method 3 : using list 
    output3 = ""
    lst1 = []
    lst2 = []
    for char in word :
        if char not in lst1:
            lst1.append(char)
        else :
            lst2.append(char)

    for char in word :
        if char in lst1 and char not in lst2:
            output3 = char
            break

    # method 4 : using set 
    output4 = ""
    seen = set()
    duplicates = set()
    for char in word:
        if char in seen:
            duplicates.add(char)
        else:
            seen.add(char)

    for char in word:
        if char not in duplicates:
            output4 = char
            break


    return f"{output1} \n {output2} \n {output3} \n {output4}"


print(Non_repeating("mamdev"))






    