N = 26
low = 0
high = 1000
guess = (low + high) / 2
count = 0
while(guess != N):
    if guess < N:
        low = guess
    else:
        high = guess
    count +=1
    guess = (low + high) // 2
print(f"You guess in {count} guesses. N is {int(guess)}")