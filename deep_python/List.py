our_targets = []

def find_target(numbers, target):

    for n in range(len(numbers)):

        for i in range(n+1, len(numbers)):
            if numbers[n] + numbers[i] == target:
                print(f"our numbers are {numbers[n]}, {numbers[i]}")

           

numbers = [1,3,4,4,9,6,5]
find_target(numbers, 14)