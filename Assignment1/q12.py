import re

# --- 1. Naive String Pattern Matching ---

def naive_string_match(text, pattern):
    """
    Finds all occurrences of 'pattern' in 'text'.
    Returns a list of starting indices.
    """
    n = len(text)
    m = len(pattern)
    matches = []
    
    # Slide the pattern one by one
    for i in range(n - m + 1):
        # Check for a match at this position
        j = 0
        while j < m:
            if text[i + j] != pattern[j]:
                break
            j += 1
            
        if j == m:  # If inner loop completed, a match was found
            matches.append(i)
            
    return matches

# --- 2. Rule-Based Matching (Chatbot) ---

def chatbot_rule_matcher(user_input):
    """
    Uses regular expressions (regex) for flexible
    rule-based pattern matching.
    """
    
    # Define rules as (pattern, response)
    # Regex patterns:
    # \b = word boundary
    # .* = zero or more of any character
    # (?) = optional group
    # (A|B) = A or B
    # \d+ = one or more digits
    
    rules = [
        (r'\b(hi|hello|hey)\b.*', "Hello! How can I help you today?"),
        (r'.*my name is (.*)', "Nice to meet you, {0}!"),
        (r'.*what is your name.*', "I am a simple AI bot."),
        (r'.*\b(weather|temperature)\b.*', "I am not equipped to check the weather."),
        (r'.*order number (\d+).*', "Checking on order number {0}..."),
        (r'\b(bye|exit|quit)\b.*', "Goodbye! Have a nice day."),
    ]

    for pattern, response in rules:
        match = re.search(pattern, user_input, re.IGNORECASE)
        
        if match:
            # Check if we captured a group (like a name or number)
            if match.groups():
                # Get the first captured group
                captured_group = match.group(1)
                return response.format(captured_group)
            else:
                return response
                
    return "I'm sorry, I don't understand that."

# --- Test the Algorithms ---
if __name__ == "__main__":
    
    print("--- 1. Naive String Match ---")
    text = "ABAAABABCABCA"
    pattern = "ABC"
    matches = naive_string_match(text, pattern)
    print(f"Text: {text}")
    print(f"Pattern: {pattern}")
    print(f"Matches found at indices: {matches}")
    
    print("\n--- 2. Rule-Based Chatbot Matcher ---")
    print(f"Input: 'Hello there!'")
    print(f"Bot: {chatbot_rule_matcher('Hello there!')}")
    
    print(f"\nInput: 'My name is Somu'")
    print(f"Bot: {chatbot_rule_matcher('My name is Somu')}")
    
    print(f"\nInput: 'Can you tell me about my order number 12345?'")
    print(f"Bot: {chatbot_rule_matcher('Can you tell me about my order number 12345?')}")
    
    print(f"\nInput: 'That's all, bye.'")
    print(f"Bot: {chatbot_rule_matcher('Thats all, bye.')}")