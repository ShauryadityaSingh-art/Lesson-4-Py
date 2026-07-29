team1 = 100
team2 = 95
team3 = 130
team4 = 110
team5 = 45
 
total = team1 + team2 + team3 + team4 + team5
average = total / 5
 
print("Total points       :", total)
print("Average per team   :", average)
 
stars_per_point = 5
reward_stars = total * stars_per_point
print("Total reward stars :", reward_stars)
 
boxes = reward_stars // 25
leftover = reward_stars % 25
 
print("Full boxes packed  :", boxes)
print("Leftover stars     :", leftover)

last_week = 400
print("Better than last week? :", total > last_week)
print("Same as last week?     :", total == last_week)
print("At least as good?      :", total >= last_week)
 
total += 20
print("After bonus points :", total)
 
total -= 30
print("After missed tasks :", total)
 
reward_stars = total * stars_per_point
boxes = reward_stars // 25
 
print("Final boxes packed :", boxes)
