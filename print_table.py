def print_table(a):
  print(len(a));
  for j in range(len(a)+1): 
        for i in range(3):
            print(a[i][j], end=' ')
        print('\n')
                

def main():
    tableData = [['apples', 'oranges', 'cherries', 'banana'],
             ['Alice', 'Bob', 'Carol', 'David'],
             ['dogs', 'cats', 'moose', 'goose']]
    print_table(tableData);

main()
