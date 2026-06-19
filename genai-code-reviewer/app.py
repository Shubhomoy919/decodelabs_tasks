from reviewer import review_code

file_name = input("Enter file name: ")

allowed = ["py", "js", "java"]

try:

    extension = file_name.split(".")[-1]

    if extension not in allowed:
        print("Unsupported file type.")
        exit()

    print(f"\nDetected Language: {extension.upper()}")

    with open(file_name, "r", encoding="utf-8") as file:
        code = file.read()

    result = review_code(code)

    print("\n" + "=" * 50)
    print("CODE REVIEW REPORT")
    print("=" * 50 + "\n")

    print(result)

except FileNotFoundError:
    print("Error: File not found.")

except Exception as e:
    print(f"Error: {e}")