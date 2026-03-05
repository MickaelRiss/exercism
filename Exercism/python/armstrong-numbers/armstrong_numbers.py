def is_armstrong_number(number):
    sum = 0
    length = len(str(number))
    for num in str(number):
        sum += int(num) ** length

    return sum == number
