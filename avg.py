# Get scores for 5 subjects
scores = []
for i in range(5):
    while True:
        try:
            score = float(input(f"Enter score for subject {i+1} (0-100): "))
            if 0 <= score <= 100:
                scores.append(score)
                break
            else:
                print("Please enter a score between 0 and 100.")
        except ValueError:
            print("Invalid input. Please enter a number.")

# Calculate average score
average_score = sum(scores) / len(scores)

# Assign grade based on average score
if average_score >= 90:
    grade = 'A'
elif average_score >= 80:
    grade = 'B'
elif average_score >= 70:
    grade = 'C'
elif average_score >= 60:
    grade = 'D'
else:
    grade = 'F'

# Print results
print(f"Your scores: {scores}")
print(f"Your average score is: {average_score:.2f}")
print(f"Your grade is: {grade}")