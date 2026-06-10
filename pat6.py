open("pat6.txt","w").write(" ")

for i in range(4):
    for j in range(4):
        print("#",end=" ")
        open("pat6.txt","a").write("# ")
    print()
    open("pat6.txt","a").write("\n")