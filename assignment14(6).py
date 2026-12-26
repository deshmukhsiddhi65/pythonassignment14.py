checkodd=lambda no: no%2 != 0
def main():
    no = int(input("enter a number"))
    result=checkodd(no)
    print("checkodd is number :",result)
if __name__ =="__main__":
    main()