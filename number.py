import random

number = random.randint(1000 ,9999)

while True:
	guess = int(input("enter guess :"))
	
	if guess > number:
		print("too high")
		
	elif guess < number:
		print("too small")
		
	else:
		print("correct your guess", guess)
	

	
