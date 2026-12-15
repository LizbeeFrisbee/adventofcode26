file = open('day_01/input.txt', 'r')
numbers = [int(line.rstrip()) for line in file]
uniqueNums : list[int] = []
unumdic : dict[int,int] = {}
finalNums : list[int] = []
#print(uniqueNums)

def get_num_count(inputNum : int):
    count : int = 0
    for i in numbers:
        if i == inputNum:
            count += 1

    return count

def get_unique_numbers():
    for num in numbers:
        if num not in uniqueNums:
            unumdic.update({num: get_num_count(num)})

    # get the elements with the highest value and delete them
    for i in range(3):
        currentValue = max(unumdic, key=lambda key: unumdic[key])
        finalNums.append(currentValue)
        del unumdic[currentValue]


get_unique_numbers()

print(finalNums)
print("final result: " + str(finalNums[0]*finalNums[1]*finalNums[2]))

