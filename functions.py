#player 1
coins =5
diamons =2
score =coins* 10 + diamons *50
print(score)

#def keyword
# function name
def welcome():
    print("Welcome to the game")

welcome()
welcome()
#void type
def welcome(name):
    print("Welcome ", name)

welcome("Anmol Shakya")
#return type
#function_name , how many inputs()
def score_calculate(coins, diamonds):
    score = coins*10 + diamonds* 50
    return score
print(score_calculate(5,10))
print(score_calculate(3,8))

def convert_to_seconds(minutes):
    return minutes*60
duration= int(input("enter the duration in minutes: "))
result=convert_to_seconds(duration)
print("Total seconds: ", result)

def convert_temp(c):
    return c*9/5+32

temp =float(input("Enter temperatue in celsius: "))
result = convert_temp(temp)
print(round(result,2))