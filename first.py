
def table(n): 
    for i in range(1, n):
        prod=n*i
        print(n,"X", i, " = ", prod)
    print("For has finished executing")

def isPalindrome(number):
    originalNumber=number
    reversedNumber=0
    while(number>0):
        digit=number%10
        reversedNumber=reversedNumber*10+digit
        number=number/10
    return originalNumber==reversedNumber

print(isPalindrome(101))