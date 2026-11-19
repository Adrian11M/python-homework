"""names = ["Ana","Mihai","Elena"]
scores = [88,92,79]
for name, score in zip(names,scores):
    print(f"{name}:{score}
'ex 1'
shopping_list = ["milk", "bread", "coffee"]

shopping_list.append("eggs")
shopping_list.insert(1,"butter")
shopping_list.remove("bread")
shopping_list.sort()
for index, item in enumerate(shopping_list):
    print(f"{index}: {item}")

print(f"{len(shopping_list)} items")


anna_guests = {"Ana","Mihai","Elena","Radu"}
radu_guests = {"Elena","Radu","Ioana","Vlad"}

union = anna_guests | radu_guests
print(f"All:{len(union)} people")

intersection = anna_guests & radu_guests
print(f"Both: {intersection}")

difference = anna_guests - radu_guests
print(f"Only Ana: {difference}")

symm_diference= anna_guests ^ radu_guests
print(f"Exactly one: {symm_diference}")"""

matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9],
]

rand=len(matrix)



sume_randuri = [sum(rand) for rand in matrix]

print(f"Suma rand: {sume_randuri}") 








