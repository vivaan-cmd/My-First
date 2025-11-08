def calculator():
    a=float(input("enter a number"))
    b=float(input("enter a number"))
    c=input("enter '+' for addition, enter '-' for subtraction, enter'*' for multiplication, enter '/' for division ")
    if c=='+':
      result=a+b
      print(result)
    elif c=='-':
       result=a-b
       print(result)
    elif c=='*':
        result=a*b
        print(result)
    elif c=='/':
        if b==0:
            print("invalid input")
            b=float(input("enter a valid value for b"))
        result=a/b                                                              
        print(result)
    else:
        print("invalid")
        return
        

    while True:
        b=float(input("enter a number"))
        c=input("enter '+' for addition, enter '-' for subtraction, enter'*' for multiplication, enter '/' for division and = to end the loop")
        if c=='=':
            break
        elif c=='+':
           result+=b
           print(result)
        elif c=='-':
            result-=b
            print(result)
        elif c=='*':
            result*=b
            print(result)
        elif c=="/":
            if b==0:
                print("invalid input")
                continue
            result/=b
            print(result)

calculator()