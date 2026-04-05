import random
import string

def generate_random_password(length=12):
    chars = string.ascii_letters + string.digits + "!@#$%^&*"
    password = ''.join(random.choice(chars) for _ in range(length))
    return password

def roll_dice():
    return random.randint(1, 6)

def main():
    print("🎲 Dice Roll:", roll_dice())
    print("🔐 Random Password:", generate_random_password(16))

if __name__ == "__main__":
    main()
