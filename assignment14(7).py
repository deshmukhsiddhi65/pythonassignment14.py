divisible =lambda no: no%5 ==0
def main():
    no=int(input("enter a number" ))
    result=divisible(no)
    print("divisible is number :",result)
if __name__ == "__main__":
    main()