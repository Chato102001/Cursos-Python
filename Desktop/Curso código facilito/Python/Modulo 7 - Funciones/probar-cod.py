# docstrings

def palindromo(sentence):
    """Permite conocer si un string es, o no, un palindromo
    
    Args:
        - sentence (String)

    Return:
        - Bool

    Examples: 
    >>> palindromo('oso')
    True

    >>> palindromo('Anita lava la tina')
    True

    >>> palindromo('CodigoFacilito')
    False    
    """
    sentence = sentence.lower().replace(' ','')
    return sentence == sentence[::-1]

