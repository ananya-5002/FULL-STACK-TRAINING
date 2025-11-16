#write a program to find frequency of each numbers from a given list e.g. marks=[12,34,67,12,34] and constraint-0(n)
def frequency_count(marks):
    freq = {} 
    for num in marks:  # O(n) loop
        freq[num] = freq.get(num, 0) + 1
    return freq
marks = [12, 34, 67, 12, 34]
result = frequency_count(marks)
print(result) 
