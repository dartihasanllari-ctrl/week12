number=1
even_numbers=0
odd_numbers=0
while number!=0:
    number=int(input("what is the number"))
    if  number%2==0:
        even_numbers+=1
    else:
        odd_numbers+=1
print("odd numbers are",odd_numbers,"and even numbers are",even_numbers)
