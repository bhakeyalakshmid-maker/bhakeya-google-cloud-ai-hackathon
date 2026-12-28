"""Week 1 Mandatory Practice: Five Conditional and Loop Exercises.

Domain 1 - Challenge 32: Google Cloud AI Hackathon (Evonence)
"""


def exercise_1_even_or_odd(number):
    """Check whether a number is even or odd."""
    if number % 2 == 0:
        return f"{number} is Even"
    return f"{number} is Odd"


def exercise_2_grade_calculator(marks):
    """Return a simple grade based on marks (0-100)."""
    if marks < 0 or marks > 100:
        return f"{marks}: Invalid marks"
    if marks >= 90:
        return f"{marks}: Grade A"
    elif marks >= 75:
        return f"{marks}: Grade B"
    elif marks >= 60:
        return f"{marks}: Grade C"
    elif marks >= 50:
        return f"{marks}: Grade D"
    else:
        return f"{marks}: Needs Improvement"


def exercise_3_sum_first_n(n):
    """Calculate the sum of natural numbers from 1 to n using a for loop."""
    total = 0
    for i in range(1, n + 1):
        total += i
    return total


def exercise_4_multiplication_table(number, limit=5):
    """Generate multiplication table lines for a number using a for loop."""
    lines = []
    for i in range(1, limit + 1):
        lines.append(f"{number} x {i} = {number * i}")
    return lines


def exercise_5_count_vowels(text):
    """Count vowels in a given string using a loop and condition."""
    vowels = "aeiouAEIOU"
    count = 0
    for ch in text:
        if ch in vowels:
            count += 1
    return count


def main():
    print("=== Domain 1: Week 1 Conditional & Loop Exercises ===\n")

    print("Exercise 1 - Even or Odd:")
    for num in [7, 12, 0]:
        print(" ", exercise_1_even_or_odd(num))

    print("\nExercise 2 - Grade Calculator:")
    for score in [95, 81, 64, 52, 38]:
        print(" ", exercise_2_grade_calculator(score))

    print("\nExercise 3 - Sum of First N Natural Numbers:")
    for n in [5, 10]:
        print(f"  Sum from 1 to {n} = {exercise_3_sum_first_n(n)}")

    print("\nExercise 4 - Multiplication Table of 4 (1 to 5):")
    for line in exercise_4_multiplication_table(4, 5):
        print(" ", line)

    print("\nExercise 5 - Count Vowels in Text:")
    sample_text = "Google Cloud AI Hackathon"
    print(f'  "{sample_text}" has {exercise_5_count_vowels(sample_text)} vowels')


if __name__ == "__main__":
    main()
