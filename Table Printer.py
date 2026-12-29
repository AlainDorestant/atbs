
def reformat(data):
    new_lst = []
    lst_of_lst =[]
    column = 0
    for column in range(len(data[column])):
            for row in range(len(data)):
                 new_lst.append(data[row][column])
            lst_of_lst.append(new_lst)
            new_lst =[]

    return lst_of_lst

def longest_str(lst):
     biggest = 0
     for word in lst:
        new = len(word)
        if (new > biggest):
            biggest = new
     return biggest

       


def printTable(data):
    if not data:
        return
    column = 0
    colWidths = []
    for row in data:
        width = longest_str(row)
        colWidths.append(width)
    
    new_table = reformat(data)   
    for column in new_table:
        for i in range(len(column)):
            column[i]= column[i].rjust(colWidths[i])
        print (" ".join(column))
        
        
                
         
        

      


def main():
    tableData = [['apples', 'oranges', 'cherries', 'banana'],
             ['Alice', 'Bob', 'Carol', 'David'],
             ['dogs', 'cats', 'moose', 'goose']]
    data2 =[['ball','doll','shower','fall','hall'],
            ['night','kite','dice','mice','minecraft']]

    data3 = [['night','kite','dice','mice'],['ball','doll','shower','fall'],['kite','dice','mice','minecraft']]
    data4 = [['dogs', '', 'moose', 'goose']]
    # printTable(tableData)
    # printTable(data2)
    # printTable(data3)
    printTable(data4)
    
main()
 