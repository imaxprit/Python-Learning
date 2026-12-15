# Palindrome Sentence

def is_palindrome_sentence(sentence):
    # Filter out punctuation and spaces, convert to lowercase
    clean_chars = [char.lower() for char in sentence if char.isalnum()]
    
    # Join into a string
    clean_str = "".join(clean_chars)
    
    # Compare with its reverse
    return clean_str == clean_str[::-1]

# Usage
test_s = "A man, a plan, a canal: Panama"
print(f"Is palindrome? {is_palindrome_sentence(test_s)}")