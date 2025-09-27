def reverse_number(num): 
    if len(str(num)) == 0 or len(str(num)) == 1: 
        return num 
    last_digit = num % 10 
    if num // 10 > 0:  
        number = reverse_number(int(num / 10)) 
    return last_digit * (10 ** (len(str(num)) - 1)) + number 
    
    


number  = int(input("Enter a number: ")) 
print("Reversed Number: ", reverse_number(number))
