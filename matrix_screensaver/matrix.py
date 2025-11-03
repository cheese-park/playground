import os
import random
import sys
import time

def main():
    """
    Generates a Matrix-style digital rain animation.
    """
    try:
        width, height = os.get_terminal_size()
    except OSError:
        width, height = 80, 24

    chars = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789!@#$%^&*()-=_+[]{}|;':,./<>?`~"
    drops = [-1] * width

    # Hide cursor
    sys.stdout.write("\033[?25l")
    sys.stdout.flush()

    try:
        while True:
            # Clear screen
            sys.stdout.write("\033[2J\033[H")

            for i in range(width):
                if drops[i] == -1 and random.random() < 0.02:
                    drops[i] = random.randint(0, height - 1)

                if drops[i] != -1:
                    # Draw the drop
                    for j in range(random.randint(3, 8)): # Variable length tail
                        if drops[i] - j >= 0:
                            char = random.choice(chars)
                            # Move cursor and print
                            sys.stdout.write(f"\033[{drops[i] - j};{i}H")
                            if j == 0:
                                # Bright head
                                sys.stdout.write(f"\033[37m{char}\033[0m")
                            else:
                                # Green tail
                                sys.stdout.write(f"\033[32m{char}\033[0m")

                    drops[i] += 1
                    if drops[i] >= height:
                        drops[i] = -1

            sys.stdout.flush()
            time.sleep(0.1)

    except KeyboardInterrupt:
        pass
    finally:
        # Show cursor
        sys.stdout.write("\033[?25h")
        sys.stdout.flush()

if __name__ == "__main__":
    main()
