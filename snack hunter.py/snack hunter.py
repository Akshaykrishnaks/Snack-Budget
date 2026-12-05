snacks = [("samosa", 20),
          ("chips ", 35),
          ("puffs ", 50),
          ("shake ",70),
          ("sandwich ",90),
          ("pizza",120)
]

left = 0 
right = len(snacks) - 1
target = 200 

while left < right: 
    total = snacks[left][1] + snacks[right][1]

    if total == target:
        print(snacks[left][0],"+",snacks[right][0],"=",total)
        break
    elif total < target :
        left+= 1
    else:
        right -=1