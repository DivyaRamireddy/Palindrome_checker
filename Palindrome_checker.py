# 🔄 Palindrome Checker

def is_palindrome(text: str) -> bool:
    # Remove spaces and convert to lowercase
    cleaned = "".join(char.lower() for char in text if char.isalnum())
    return cleaned == cleaned[::-1]

def main():
    print("🔄 Welcome to Palindrome Checker 🔄")
    while True:
        word = input("\nEnter a word or sentence (or type 'exit' to quit): ")
        if word.lower() == "exit":
            print("👋 Exiting... Goodbye!")
            break
        if is_palindrome(word):
            print(f"✅ '{word}' is a Palindrome!")
        else:
            print(f"❌ '{word}' is NOT a Palindrome.")

if __name__ == "__main__":
    main()
