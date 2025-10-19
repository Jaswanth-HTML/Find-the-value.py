import sys

l1 = {
    1:10, 2:20, 3:30, 4:40, 5:50
}

l2 = {
    6:60, 7:70, 8:80, 9:90, 10:100
}

ask = (input("Make a choice list1(l1) or list2(l2) "))

if ask == "l1":
    print(l1)
    x = (input("Do you want to add or delete an item "))
    if x == "add":
        y = (input("What key do you want to add "))
        z = (input("What value do you want to add "))
        l1[y] = z
        print(l1)
    elif x == "delete":
        print(l1)
        y = (input("Type a key to delete "))
        del l1[y]

if ask == "l2":
    print(l2)
    x = (input("Do you want to add or delete an item "))
    if x == "add":
        y = (input("What key do you want to add "))
        z = (input("What value do you want to add "))
        l2[y] = z
        print(l2)
    elif x == "delete":
        print(l2)
        y = (input("Type a key to delete "))
        del l2[y]
else:
    sys.exit("There is no other dictionaries except list1(l1) or list2(l2)")