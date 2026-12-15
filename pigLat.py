import logging
import copy
logging.basicConfig(filename= r'C:\Users\alain\OneDrive\Desktop\important_docs\cs\code\abs\piglatdebuglog.txt', level=logging.DEBUG, format='%(message)s')
VOWELS = ['a','e','i','o','u','y']
VOWELS_ENDING = 'yay'
CONSONANT_ENDING = 'ay'

sentence = 'My name is AL SWEIGART and I am 4,000 years old'
sentence_lst= sentence.split(' ')
logging.debug(f'senetence_lst:{sentence_lst}')
for word in range (len(sentence_lst)):
    sentence_lst[word] = list(sentence_lst[word])
    logging.debug(f'senetence_lst 2:{sentence_lst}')
logging.debug('___________Conversion done______________')
for word in sentence_lst: 
    logging.debug(f'word:{word} xkczkcnkzncxzkn')
    oldword = copy.deepcopy(word)
 
    for letter in oldword:
        if word[-1] == CONSONANT_ENDING:
            break
            
        logging.debug(f'oldletter: {letter}')
        logging.debug(f'wordb4: {word}')
        logging.debug(f'wordb4: {oldword}')
        if letter.lower() in VOWELS and oldword.index(letter) !=0:
            logging.debug(f'wordvowel: {word}')
            word.append(CONSONANT_ENDING)
            logging.debug(f'wordvowel2: {word}')
        
        if letter.lower() in VOWELS and letter.isalpha() and oldword.index(letter) == 0:
            word[0]= word[0].lower()
            logging.debug(f'word2:{word}')
            if sentence_lst.index(word) == 0:
                word[0]= word[0].upper()
            word.append(VOWELS_ENDING)
            break
        if letter.lower() not in VOWELS:
                if word.index(letter) != -1:
                    logging.debug(f'letter: {letter}')
                    word_removed =word[0]
                    word.remove(word[0])
                    word.append(word_removed.lower())
                
                
                if sentence_lst.index(word) == 0:
                    word[0]= word[0].upper()
                    logging.debug(f'word2:{word}')
        

    continue       

for word in range (len(sentence_lst)):
    logging.debug(f'word2join:{sentence_lst[word]}')
    sentence_lst[word] = ''.join(sentence_lst[word])
    logging.debug(f'word JOIN:{sentence_lst[word]}')
    logging.debug(sentence_lst)
# print(f'sentect234: {sentence_lst}')
logging.debug(f'joined sentence: {sentence_lst}')
print(f'final: {' '.join(sentence_lst)}')

    
            


    

