Player=input("ENTER THE PLAYER NAME:")
Games_played= int(input("ENTER THE HOW MANY MATCHES PLAYED: "))
Total_score =0                  
for i in range(Games_played):
  score=int(input("Enter the score of game: "))
  Total_score+=score
Average_score=(Total_score/Games_played)
print(f"The player is {Player}")
print(f"No. of games played is {Games_played}")
print(f"The total score of game is {Total_score}")

print(f"The average score of matches is{Average_score:.2f}")
