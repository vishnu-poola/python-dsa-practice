s=input("enter the word: ")
n=len(s)//2
m=len(s)
is_palindrome = True
for i in range(n):
    l=s[i] 
    v=s[m-i-1]
    if l!=v:
        is_palindrome = False  
        break
if is_palindrome:
    print("palindrome")
else:
    print("not")


