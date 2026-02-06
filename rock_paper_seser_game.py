yp = 0
op = 0
oppent={"rock","paper","seser"}
t=int(input("number of rounds : "))
i=1
while i<=t :
    user=input("enter the word(rock, paper, seser) : ")
    p=oppent.pop()
    if p == "rock" and user == "rock" :
        print("no one get point !")
        print(f"oppent give {p}")
        i+=1
        oppent.add(p)
        continue
    elif p == "rock" and user == "paper" :
        yp+=1
        print("* you win this round *")
        print(f"oppent give {p}")
        i+=1
        oppent.add(p)
    elif p == "rock" and user == "seser" :
        op += 1
        print("! you loose this round !")
        print(f"oppent give {p}")
        i+=1
        oppent.add(p)
    elif p == "paper" and user == "rock" :
        op+=1
        print("! you loose the round !")
        print(f"oppent give {p}")
        i+=1
        oppent.add(p)
    elif p == "paper" and user == "paper" :
        print("no one get point in this round !")
        print(f"oppent give {p}")
        i+=1
        oppent.add(p)
        continue
    elif p == "paper" and user == "seser" :
        yp+=1
        print("* you win this round *")
        print(f"oppent give {p}")
        i+=1
        oppent.add(p)
    elif p == "seser" and user == "rock" :
        yp+=1
        print("* you win this round *")
        print(f"oppent give {p}")
        i+=1
        oppent.add(p)
    elif p == "seser" and user == "paper":
        op+=1
        print("! you loose this round !")
        print(f"oppent give {p}")
        i+=1
        oppent.add(p)
    elif p == "seser" and user == "seser" :
        print("no one get point in this round !")
        print(f"oppent give {p}")
        i+=1
        oppent.add(p)
        continue
print("\n")
print(f"you have score {yp} points")
print(f"oppent have score {op} points")
print("\n")
if yp>op :
    print(f"*** IN THIS MATCH THE WINNER IS YOU ***")
elif op>yp :
    print(f"!!! OOOH YOU HAVE LOOSE THE MATCH !!!")
else :
    print(f"--- THE MATCH IS DRAA, YOU GOT {yp} AND OPPEND GOT {op} ---")