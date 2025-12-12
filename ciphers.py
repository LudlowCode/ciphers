def caesar_cipher(input_string, shift_amount):
    """Returns a lower-case string which is the letter from input string shifted (Extension 0 is to allow multiple-letter strings). Note that 'z', when shifted by one goes to 'a'. 

    Args:
        input_string (str): The plaintext.
        shift_amount (int): How many places to shift. Extension 1 is to allow positive and negative shifts.

    Returns:
        str: The shifted string (lower case)
    """    
    return 'd'

'''Here are the tests. Hints: 
ord('a') is a built-in function that returns 97.
chr(97) is a built-in function that returns 'a'.
You might need an if/else and Extension 0 will need a loop for sure!

'''
assert caesar_cipher('a',3)=='d'
assert caesar_cipher('f',2)=='h'
#assert caesar_cipher('add',3)=='dgg' #Extension 0
#assert caesar_cipher('add',-1)=='zcc' #Extension 1
