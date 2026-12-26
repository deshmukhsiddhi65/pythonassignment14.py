minimum =lambda a,b: a if a<b else b
def main():
    a = int(input("enter a number"))
    b =int(input("enter a number"))
    result =minimum(a,b)
    print("minimum is number:",result)

if __name__=="__main__":
    main()