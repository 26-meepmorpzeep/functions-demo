# ============================================
# Program: Personalized Functions Demo
# Author: Al Vincent Bisoña
# Topic: Functions (with variables, expressions, conditionals, input)
# ============================================

# Functions allow us to reuse code by grouping
# logic into named blocks that can be called anytime.

# -------------------------------
# Example 1: Motorcycle fuel check
# -------------------------------
def check_fuel(capacity, used):
    """Returns remaining fuel in liters."""
    return capacity - used

print("Example 1: Remaining fuel =", check_fuel(5, 2), "liters")

# -------------------------------
# Example 2: Gaming performance check (Valorant KDA)
# -------------------------------
def valorant_kda(kills, deaths, assists):
    """Calculates KDA ratio in Valorant."""
    if deaths == 0:  # avoid division by zero
        return kills + assists
    return (kills + assists) / deaths

print("Example 2: Valorant KDA =", valorant_kda(20, 5, 7))

# -------------------------------
# Example 3: Basketball performance
# -------------------------------
def basketball_performance(points):
    """Evaluates performance based on points scored."""
    if points >= 30:
        return "Star player performance!"
    elif points >= 15:
        return "Solid contribution to the team."
    else:
        return "Keep practicing — you'll improve your stats."

print("Example 3:", basketball_performance(25))

# -------------------------------
# Example 4: Cooking ingredient check
# -------------------------------
def can_make_omelet(eggs, milk):
    """Checks if ingredients are enough for an omelet."""
    return eggs >= 2 and milk >= 1

print("Example 4: Enough for omelet?", can_make_omelet(2, 1))

# -------------------------------
# Example 5: Music mood suggestion
# -------------------------------
def music_suggestion(mood):
    """Suggests music based on mood rating (1-10)."""
    if mood >= 8:
        return "Play some upbeat Jeff Buckley-style music!"
    elif mood >= 5:
        return "Chill vibes — maybe listen to something mellow."
    else:
        return "Haunting songs might match your mood right now."

try:
    mood_rating = int(input("\nExample 5: Rate your mood (1-10): "))
    print(music_suggestion(mood_rating))
except ValueError:
    print("Invalid input! Please enter a number only.")

# ============================================
# End of Program
# ============================================
