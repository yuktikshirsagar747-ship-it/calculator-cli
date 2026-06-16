def cal_addition(a,b):
          return convert_f_to_int(a+b)
def cal_subtract(a,b):
        return convert_f_to_int(a-b)
def cal_multiply(a,b):
        return convert_f_to_int(a*b)
def cal_divide(a,b):
    divide=a/b 
    return(divide)
def convert_f_to_int(result):
      if(result==int(result)):
            return int(result)
      return result
print('*=*=*WELCOME TO THE CALCULATOR=*=*=*')                      
while True:
        choice=str(input('===***PLEASE ENTER YOUR CHOICE IN THE CALCULATOR***===\n'
                             '1)ADDITION \n'
                             '2)SUBTRACT \n'
                             '3)MULTIPLY \n'
                             '4)DIVISION \n'
                             '5) EXIT \n'
                             'YOUR CHOICE IS:-')) 
        if(choice not in ('1','2','3','4','5')):
                print('*=*'*20 )
                print('============INVALID CHOICE===========')
                print('*=*'*20 )
                print('\n')
                continue
        elif(choice=='5'):
             print('THANKS FOR USING THIS CALCULATOR..!!!!\n\n') 
             break
        else:
                a=float(input('Enter the value of Number 1:-'))
                b=float(input('Enter the value of Number 2:-'))    
                if(choice=="1"):
                 print("YOUR CHOICE IS :-ADDITION")
                 print('YOUR ANSWER IS :- ',cal_addition(a,b))
                 print("\n") 
                elif(choice=="2"):
                 print('YOUR CHOICE IS :-SUBTRACTION')
                 print('YOUR ANSWER IS :-',cal_subtract(a,b))
                 print("\n")    
                elif(choice=='3'):
                 print('YOUR CHOICE IS :-MULTIPLICATION')
                 print('YOUR ANSWER IS :- ',cal_multiply(a,b))
                 print("\n")
                elif(choice=='4'):
                 print('YOUR CHOICE IS :-DIVISION')
                 if(b==0):
                        print('error ..!!!\n'
                      "CAN'T BE DIVIDED BY ZERO..!!!\n\n")
                 else:
                        print('YOUR ANSWER IS :- ',cal_divide(a,b))
                        print("\n")    
                 