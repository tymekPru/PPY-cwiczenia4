def best3(lst: list):
    leaders = []
    for x in lst:
        if len(leaders)<3:
            leaders.append(x)
            continue
        if x[1] > leaders[2][1]:
            leaders.append(x)
            leaders.sort(key=lambda y: y[1],reverse=True)
            leaders.pop()
            print("leaders changed:",leaders)
        


lst = [ ('a', 14), ('b', 17), ('a', 15), ('b', 7),
    ('c', 16), ('e', 10), ('f', 14), ('e', 17),
    ('a', 13), ('c', 19), ('d', 15), ('b', 18),
    ('d', 11), ('a', 12), ('d', 10), ('d', 10)
]

best3(lst)