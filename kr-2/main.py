def try_deconstruct(text, separator):
    if not isinstance(text, str) or not isinstance(separator, str) or text == "":
        raise ValueError("Некоректні вхідні дані")
    
    if len(separator) != 1:
        raise ValueError("Роздільник має бути одним символом")

    result = []
    current_word = ""

    for char in text:
        if char == separator:
            result.append(current_word)
            current_word = ""
        else:
            current_word += char
            
    result.append(current_word)
    return result

def counter(lst, target):
    total = 0
    
    for item in lst:
        if isinstance(item, list):
            total += counter(item, target)
        elif item == target:
            total += 1
            
    return total

def palindrome(text):
    clean_text = text.replace(" ", "").lower()
    
    if len(clean_text) <= 1:
        return True
        
    if clean_text[0] != clean_text[-1]:
        return False
        
    return palindrome(clean_text[1:-1])