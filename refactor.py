//Exercițiul 1 
TAX_RATES = {
    "food": 0.09,
    "electronics": 0.19,
    "books": 0.05,
}

def calc_price(product_type: str, price: float) -> float:
    """
    Return final price including tax for the given product type.
    Raises ValueError if the product type is unknown.
    """
    try:
        rate = TAX_RATES[product_type]
    except KeyError:
        raise ValueError(f"Unknown product type: {product_type}")
    return price * (1 + rate)
# This code defines a dictionary of tax rates for different product types and a function to calculate the final price including tax. 
# The function retrieves the appropriate tax rate based on the product type and raises an error if the product type is not recognized.  

//Exercițiul 2
def handle_command(cmd):
    def start():
        print("Starting...")

    def stop():
        print("Stopping...")

    def restart():
        print("Restarting...")

    commands = {
        "start": start,
        "stop": stop,
        "restart": restart,
    }

    commands.get(cmd, lambda: print("Unknown command"))()  
# This code defines a function that handles different commands by mapping command strings to their corresponding functions. 
# It uses a dictionary to associate command names with functions and executes the appropriate function based on the input command.  

//Exercițiul 3
def filter_and_sort(numbers):
    return sorted(n for n in numbers if n % 2 == 0)  
# This code defines a function that filters out even numbers from a list and returns them sorted in ascending order.    

//Exercițiul 4
def is_palindrome(word: str) -> bool:
    """Return True if the given word is a palindrome (case-insensitive, ignores non-alphanumerics)."""
    if not isinstance(word, str):
        raise TypeError("word must be a str")
    s = ''.join(ch.lower() for ch in word if ch.isalnum())
    return s == s[::-1]

def print_palindrome(word: str) -> None:
    """Compatibility wrapper that prints the result in Romanian."""
    print("Este palindrom" if is_palindrome(word) else "Nu este palindrom") 
# This code defines a function to check if a given word is a palindrome, ignoring case and non-alphanumeric characters. 
# It also includes a wrapper function that prints the result in Romanian.   

//Exercițiul 5
def remove_duplicates(numbers):
    return list(set(numbers))
# This code defines a function that removes duplicate numbers from a list by converting it to a set and then back to a list.    

//Exercițiul 6
def sum_of_digits(number: int) -> int:
    """Return the sum of the digits of the given number."""
    return sum(int(digit) for digit in str(number))

# Example usage
result = sum_of_digits(12345)
print("Suma cifrelor este:", result)
# This code defines a function that calculates the sum of the digits of a given integer by converting it to a string, iterating over each character, converting it back to an integer, and summing them up. 
