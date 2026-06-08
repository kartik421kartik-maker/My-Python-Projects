d={}
k="welcome to the pyhton "
for i in k:
    if i in d:
        d[i]+=1           
    else:
        d[i]=1
print(d)
d={}
k="kartikai"
for i in k:
    d[i]=d.get(i,0)+1
print(d)




### Problem 1: Character Frequency Counter
#..Write a program to count the frequency of each character in a given string, ignoring spaces.
s = "hello world"
d = {}
for i in s.replace(" ", ""):
    if i in d:
        d[i] += 1
    else:
        d[i] = 1
print(d)
### Problem 2: Word Frequency Counter
#.Write a program to count the frequency of each word in a given sentence.
s = "welcome to the python world welcome"
words = s.split()
d = {}
for word in words:
    if word in d:
        d[word] += 1
    else:
        d[word] = 1
print(d)
### Problem 3: Merging Two Dictionaries
#.Write a program to merge two dictionaries, adding values for common keys.
d1 = {'a': 1, 'b': 2}
d2 = {'b': 3, 'c': 4}
merged = d1.copy()
for k, v in d2.items():
    if k in merged:
        merged[k] += v
    else:
        merged[k] = v
print(merged)
### Problem 4: Finding Maximum Frequency Character
#.Write a program to find the character with the maximum frequency in a string.
s = "hello world"
d = {}
for i in s.replace(" ", ""):
    if i in d:
        d[i] += 1
    else:
        d[i] = 1
max_char = ''
max_count = 0
for k, v in d.items():
    if v > max_count:
        max_char = k
        max_count = v
print(max_char)
### Problem 5: Dictionary Inversion
#..Write a program to invert a dictionary (swap keys and values), assuming values are unique.
d = {'a': 1, 'b': 2}
inverted = {}
for k, v in d.items():
    inverted[v] = k
print(inverted)
