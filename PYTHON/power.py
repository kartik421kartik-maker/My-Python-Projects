for i in range(2,21,2):
    print(i**2)
players = eval(input("Enter Names in a list format: "))

for i in range(0, len(players) - 1, 2):
    players[i], players[i+1] = players[i+1], players[i]


print("Output List After Swaps:")
print(players)
