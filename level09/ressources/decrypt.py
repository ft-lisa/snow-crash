import sys

def hex_to_dec(value: str) -> int:
    """Convertit une chaîne hexadécimale en entier décimal."""
    value = value.strip()
    return int(value, 16)

def decrypt(numbers: list) -> str:
    result = ""
    for i in range(len(numbers)):
        val = numbers[i][1] - i
        if 0 <= val <= 0x10FFFF:
            result += chr(val)
    return result

def main():
    if len(sys.argv) < 2:
        print("Usage : python decrypt.py <hex1> <hex2> ...")
        sys.exit(1)

    numbers = []
    for arg in sys.argv[1:]:
        try:
            numbers.append((arg, hex_to_dec(arg)))
        except ValueError:
            print(f"Erreur insertion pour : {arg}")
            sys.exit(1)

    print(decrypt(numbers))

if __name__ == "__main__":
    main()