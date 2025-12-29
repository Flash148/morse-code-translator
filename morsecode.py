morse_code = {
    'A': '.-',    'B': '-...',  'C': '-.-.',  'D': '-..',
    'E': '.',     'F': '..-.',  'G': '--.',   'H': '....',
    'I': '..',    'J': '.---',  'K': '-.-',   'L': '.-..',
    'M': '--',    'N': '-.',    'O': '---',   'P': '.--.',
    'Q': '--.-',  'R': '.-.',   'S': '...',   'T': '-',
    'U': '..-',   'V': '...-',  'W': '.--',   'X': '-..-',
    'Y': '-.--',  'Z': '--..',
    '0': '-----', '1': '.----', '2': '..---', '3': '...--',
    '4': '....-', '5': '.....', '6': '-....', '7': '--...',
    '8': '---..', '9': '----.',
    ' ': '/'
}

def to_morse(text: str) -> str:
    text = text.upper()

    translated = []

    for char in text:
        if char in morse_code:
            translated.append(morse_code[char])
        else:
            translated.append('?') # Unknown character
    
    return ' '.join(translated)


if __name__ == "__main__":
    text = input("Enter text to conver to Morse code: ")
    print(to_morse(text))