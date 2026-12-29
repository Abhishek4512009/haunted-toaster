"""Haunted Toaster - it knows your toast level before you do."""
import random, sys

WHISPERS = [
    "The toast glows faintly. It knows.",
    "Eight clicks... then silence... then PERFECT TOAST.",
    "The dial moved by itself. Again.",
    "Something in the crumb tray is rearranged by morning.",
    "Your bread will toast. Your eyebrows may not survive.",
]

def predict(bread: str) -> str:
    b = bread.lower()
    if "bagel" in b:
        level = "mysteriously perfect on one side only"
    elif "sourdough" in b:
        level = "crunchy outside, smug inside"
    elif "rye" in b:
        level = "darker than your intentions"
    elif "white" in b:
        level = "pale. The toaster is disappointed in you."
    else:
        level = random.choice(["golden", "ruined", "hauntingly good"])
    return f"Bread: {bread} -> {level}. {random.choice(WHISPERS)}"

if __name__ == "__main__":
    arg = " ".join(sys.argv[1:]) or "plain white bread, nervous"
    print("HAUNTED TOASTER SAYS:")
    print(predict(arg))
