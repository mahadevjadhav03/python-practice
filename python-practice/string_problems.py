#  1.String reverse karo bina [::-1] aur reversed() ke

def string_reverse(text):

    # method 1 : using reverse parameter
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

