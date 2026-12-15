'dictionary_validator'
def isValidChessBoard(dictionary):
    #dictionary that has all the valid peices and pos.
    wpeicect = 0
    bpeicect = 0
    wpawnct = 0
    bpawnct = 0
    bkingct = 0
    wkingct = 0

    valid_positions = ['a1', 'a2', 'a3', 'a4', 'a5', 'a6', 'a7', 
                       'a8', 'b1', 'b2', 'b3', 'b4', 'b5', 'b6', 
                       'b7', 'b8', 'c1', 'c2', 'c3', 'c4', 'c5', 
                       'c6', 'c7', 'c8', 'd1', 'd2', 'd3', 'd4', 
                       'd5', 'd6', 'd7', 'd8', 'e1', 'e2', 'e3', 
                       'e4', 'e5', 'e6', 'e7', 'e8', 'f1', 'f2', 
                       'f3', 'f4', 'f5', 'f6', 'f7', 'f8', 'g1', 
                       'g2', 'g3', 'g4', 'g5', 'g6', 'g7', 'g8', 
                       'h1', 'h2', 'h3', 'h4', 'h5', 'h6', 'h7', 'h8']
    valid_peices =  ['wking', 'wqueen', 'wrook', 'wbishop', 
                     'wknight', 'wpawn', 'bking', 'bqueen', 
                     'brook', 'bbishop', 'bknight', 'bpawn']
    for k , v in dictionary.items():
        if k not in valid_positions:
            return False
        if v not in valid_peices:
            return False
        else:
            if v[0] == 'b':
                bpeicect += 1
            else:
                wpeicect += 1  #check for <= 16 peices
        if v == 'wpawn':  #check for <= 8 wpawns
            wpawnct += 1
        if v == 'bpawn':  #check for <= 8 bpawns
            bpawnct += 1
        if v == 'bking':
            bkingct += 1
        if v == 'wking':
            wkingct +=1 

    if bpawnct > 8:
        return False
    if wpawnct > 8:
        return False
    if bkingct > 1 or bkingct != 1 :
        return False
    if wkingct > 1 or wkingct != 1:
        return False
    if wpeicect > 16:
        return False
    if bpeicect > 16:
        return False

    return True


def main():
    valid1 = {'e1': 'wking', 'e8': 'bking'}
    valid2 = {'a1': 'wking', 'h8': 'bking', 'd4': 'wqueen', 'd5': 'bpawn'}
    valid3 = {'g1': 'wking', 'g8': 'bking', 'f2': 'wpawn', 'f7': 'bpawn', 'a1': 'wrook'}

    bad1 = {'e1': 'wking', 'a1': 'wrook'}
    bad2 = {'e1': 'wking', 'e8': 'bking', 'z9': 'wpawn'}
    bad3 = {'e1': 'wking', 'e8': 'bking', 'd4': 'wdragon'}
    print(isValidChessBoard(valid1))
    print(isValidChessBoard(valid2))
    print(isValidChessBoard(valid3))

    print(isValidChessBoard(bad1))
    print(isValidChessBoard(bad2))
    print(isValidChessBoard(bad3))
main()
        


        
        
        

    
    #check for 1 wK and 1 bK
    #peice name beigin with w or b
    #peice can only be valide chess peices (aka pawn knight bishop ect...)
    





    #return boolean 