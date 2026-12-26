checkeven = lambda no:no % 2== 0
def main():
    no=int(input("enter a number"))
    result=checkeven(no)
    print("checkeven is no:",result)
if __name__ =="__main__":
    main()
