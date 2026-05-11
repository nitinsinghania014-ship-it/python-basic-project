#Do Number input lena 
num1 = float(input("pehla number likho:"))
num2 = float(input("Doosra number likho:"))

print("Operation chunein:")
print("1.Add(+)")
print("2.Substract(-)")
print("3.Multiplication(*)")
print("4.Divide(/)")

choice =input("Apni pasand (1/2/3/4) likho:")

#Calculate ka logic 
if choice =='1':
    print(f"{num1}+{num2}={num1+num2}")

elif choice =='2':
     print(f"{num1}-{num2}={num1-num2}")

elif choice =='3':
     print(f"{num1}*{num2}={num1*num2}")

elif choice =='4':
 if num2!=0:
     print(f"{num1}/{num2}={num1/num2}")
 else:
     print("Error!Zero se divide nahi kar sakte.")

else:
 print("Galat option chuna hai!")