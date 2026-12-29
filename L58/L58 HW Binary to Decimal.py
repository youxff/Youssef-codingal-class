print("=== Binary to Decimal Converter ===")

binary = input("Enter a binary number: ")

try:
    decimal = int(binary, 2)
    print("Binary:", binary)
    print("Decimal:", decimal)

except ValueError:
    print("Error! Please enter only 0s and 1s.")