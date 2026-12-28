def typical(values):
    # values: a list of numbers
    # return one number that stands for the whole list
    sum = 0

    for i in range(len(values)):
        sum += values[i]
    
    print(sum)
    print(len(values))
    return sum/len(values)
    pass
