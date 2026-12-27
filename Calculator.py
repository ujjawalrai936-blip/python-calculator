class Calc:

    def add(self,a,b):
          return (a+b)
    def sub(self,a,b):
          return (a-b)
    def mul(self,a,b):
          return (a*b)
    def div(self,a,b):
          try:
                return(a/b)
          except  ZeroDivisionError:
               print("infinite ")
                      
                      

    def main(self):
         a=float(input ("enter the first number: "))
         b=float(input ("enter the second number:"))
         while True:
            print("choose 1 for add")
            print("choose 2 for sub")
            print("choose 3 for mul")
            print("choose 4 for div")
            print("choose 5 to exit")
         


            menu=int(input("choose operation:"))

            if menu==1:
              print(self.add(a,b))
            if menu==2:
              print(self.sub(a,b))
            if menu==3:
             print(self.mul(a,b))
            if menu==4:
              print(self.div(a,b))
            
            elif menu==5:
              print("bye")
              break
         

p=Calc()
p.main()
