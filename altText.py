import pyperclip
def alt_case(text):
    alt_text = '' 
    alt = True
    for ch in text:
        if alt == True:
            alt_text += ch.upper()
        else:
            alt_text += ch.lower()
        alt = not alt
    return alt_text
def main():
    text = pyperclip.paste()
    new = alt_case(text)
    print(f'new alt case: {new}')

main()
