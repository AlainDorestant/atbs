import time, sys

change_direction = False
space = ' '
space_mult = 0
try:
    while True:
        print(space * space_mult + '********')
        time.sleep(.01)
        if change_direction == False:
            space_mult+= 1
            if space_mult == 20:
                change_direction = True          
        else:
            space_mult -=1    
            if space_mult == 0:
                change_direction = False
except KeyboardInterrupt:
    sys.exit()


            
