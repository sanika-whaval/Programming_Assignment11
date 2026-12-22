no = int(input("Enter a Number:"))

count = 0

while no>0:
    count = count + 1
    no = no // 10
    
print("Number of digits:",count)
