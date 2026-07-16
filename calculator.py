def is_even(n):
    return n%2==0

def main():
    val = int(input("What is the value??"))
    if is_even(val):
        print("Even")
    else:
        print("Odd")

main()