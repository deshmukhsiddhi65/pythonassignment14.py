largest = lambda a,b,c:a if a>b and a>c else b if b>c else c
def main():
    a=int(input("enter a number"))
    b=int(input("enter a number"))
    c=int(input("enter a number"))
    result=largest(a,b,c)
    print("largest number is:",result)

if __name__=="__main__":
    main()