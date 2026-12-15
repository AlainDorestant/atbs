import random, sys, time
import logging
logging.basicConfig(level=logging.CRITICAL, format='%(message)s')

WIDTH = 10  # The number of columns
ct = 1

try:
    # For each column, when the counter is 0, no stream is shown.
    # Otherwise, it acts as a counter for how many times a 1 or 0
    # should be displayed in that column.
    columns = [0] * WIDTH
    while True:
        # Loop over each column:
        for i in range(WIDTH):
            logging.debug('i out is: ' + str(i))
            if random.random() < 0.02:
                # Restart a stream counter on this column.
                # The stream length is between 4 and 14 characters long.
                logging.debug('i in is: ' + str(i))
                columns[i] = random.randint(4, 14)
                logging.debug(columns[i])
                logging.debug('columns: ' + str(columns))
                

            # Print a character in this column:
            if columns[i] == 0:
                # Change this ' '' to '.' to see the empty spaces:
                print('.', end='')
            else:
                # Print a 0 or 1:
                
                print(random.choice([0, 1]), end='')
                columns[i] -= 1
                logging.debug(columns[i])  # Decrement the counter for this column.
        print()  # Print a newline at the end of the row of columns.
        logging.debug('row: ' + str(ct))
        ct+=1
        time.sleep(1)  # Each row pauses for one tenth of a second.
except KeyboardInterrupt:
    sys.exit()  # When Ctrl-C is pressed, end the program.