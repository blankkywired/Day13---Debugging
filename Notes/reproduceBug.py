from random import randint
dice_images = [1, 2, 3, 4, 5, 6]
#dice_num = randint(1, 6)
#print(dice_images[dice_num])

#the bug its on the dice_images[dice_num] that dont consider the real range of the list(6 elements / and range 5)
#when we calling dice_images[dice_num] we're considering that range's list its 6, but actually its 5, so, when the statement to be [dice_images[6]] will return
# an error call list index out of range

#SOLUTION:
dice_num = randint(0, 5)
print(dice_images[dice_num])