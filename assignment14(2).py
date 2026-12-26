cube =lambda no: no*no*no
def main():
    no = int(input("enter a number"))
    result = cube(no)
    print("cube is number:",result)

if  __name__=="__main__":
    main()