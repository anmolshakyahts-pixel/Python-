product_name = "Laptop"
price = 90000
quantity =2
custom_b= 12000000
is_prime = True

a = 10
b= 20 
c =30
z =a + b + c 
print(z)

print("x"+"y") #concatenation/joining

revenue = 50000
expense = 35000
total_profit = revenue - expense
print(total_profit)
print("3x growth: ", total_profit*3)

total_rev =1500000
days =30
avg_rev = total_rev/days
print("average revenue/day:", avg_rev)

print(17//5)#floor division
print(7//2)
print(7/2)
print(-9//4)
print(10%3)

#seconds into minutes
# 367 seconds long
#minutes duration?

total_s = 367
minutes = total_s//60
seconds = total_s%60
print("Minutes: ", minutes)
print("Seconds: ", seconds)

print(2**4)

principal =10000
rate =10
years =3
final_a = principal* (1+rate/100)**years
print("Final amount: ",round(final_a,3))

balance =1000
print(balance)
balance += 5000 #balance =balance +5000
print(balance)
balance -= 2000 #balance = balance -2000
print(balance)
balance *= 100 #balance =balance*100
print(balance)
balance /= 10 #balance = balance /10
print(balance)
b =67
b %=5 #balance = balance %5
print(b)

name = input("Enter your name: ")
print("Name matching: ", name =="Anmol")

age = int(input("Enter your age: "))
print("Age Checking: ", age>25)

credit_score = int(input("Enter your credit score: "))
print("Credit checking: ",credit_score>750)

print(10==10) #equal to
print(10!=20) #not equal to
print(10>20)
print(10>=20) #greater or equal
print(3<9)
print(3<=9)

age =25
salary = 9999999
credit_score = 88889
loan_eligible = (age>18) and (salary>35000) and (credit_score>750)
print(loan_eligible)
print("--")
print((10>100)or (1==1))
print(not((10>100)or (1==1)))

is_blocked = False
print(not(is_blocked))
print(True or False and True )
print(False or False and True )
print("ab"=="ab" and (1>0))

order_amount = float(input("Enter order amount: "))
is_premium = bool(int(input("Premium member(0/1): ")))
is_first_time = bool(int(input("First user(0/1): ")))

e = ((order_amount>=2000)and is_premium)or (is_first_time)
print("Eligble: ",e)

a = 10 
b= 10
print(a is b)
print(a is not b)

a = ["python","java","c++"]
print("php" in a )
print("php" not  in a )
print(10 + 5 * 2 ** 3> 40 and not False)