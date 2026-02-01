#Import random for variable crop price
from random import randint
# Game variables
#USE LIST FOR ACCEPTED VARIABLES
game_vars = {
    'day': 1,
    'energy': 10,
    'money': 20,
    'bag': {"LET":0,"POT":0,"CAU":0}
}

seed_list = ['LET', 'POT', 'CAU']
seeds = {
    'LET': {'name': 'Lettuce',
            'price': 2,
            'growth_time': 2,
            'crop_price': randint(1,5)
            },

    'POT': {'name': 'Potato',
            'price': 3,
            'growth_time': 3,
            'crop_price': randint(4,8)
            },

    'CAU': {'name': 'Cauliflower',
            'price': 5,
            'growth_time': 6,
            'crop_price': randint(12,16)
            },
}

farm = [ [None, None, None, None, None],
         [None, None, None, None, None],
         [None, None, 'House', None, None],
         [None, None, None, None, None],
         [None, None, None, None, None] ]

#-----------------------------------------------------------------------
# in_town(game_vars)
#
#    Shows the menu of Albatross Town and returns the player's choice
#    Players can
#      1) Visit the shop to buy seeds
#      2) Visit the farm to plant seeds and harvest crops
#      3) End the day, resetting Energy to 10 and allowing crops to grow
#
#      9) Save the game to file
#      0) Exit the game (without saving)
#-----------------------------------------------------------------------
def in_town(game_vars):
    show_stats(game_vars)
    print("You are in Albatross Town")
    print("-------------------------")
    print("1) Visit Shop")
    print("2) Visit Farm")
    print("3) End Day")
    print()
    print("9) Save Game")
    print("0) Exit Game")
    print("-------------------------")
    town_choice = input("Your choice? ")
    return town_choice


#----------------------------------------------------------------------
# in_shop(game_vars)
#
#    Shows the menu of the seed shop, and allows players to buy seeds
#    Seeds can be bought if player has enough money
#    Ends when player selects to leave the shop
#----------------------------------------------------------------------
def in_shop(game_vars):
    #Printing the stop menu
    show_stats(game_vars)
    print("What do you wish to buy?")
    print("Seed             Price   Days to Grow   Crop Price")
    print("--------------------------------------------------")
    count = 1
    #Print the information of each crop
    for crop in seed_list:
        print(" {}) {:<15}{:<11}{:<14}{:<6}".format(count,seeds[crop]["name"],seeds[crop]["price"],seeds[crop]["growth_time"],seeds[crop]["crop_price"],))
        count+=1
    print()
    print(" 0) Leave")
    print("--------------------------------------------------")
    crop_buy_choice = (input("Your Choice? ")).lower()
    if crop_buy_choice == "0":
        return crop_buy_choice
    else:
        #try and except for invalid inputs
        try:
            crop_buy_choice = int(crop_buy_choice)
            #bag_capacity cannot exceed 10, it is the total amount of seeds you have
            bag_capacity = 0
            for item in game_vars["bag"]:
                bag_capacity += game_vars["bag"][item]

            #prevent users from choosing negative numbers
            if crop_buy_choice > 0:
                #crop_buy_price is the price of a single crop that was chosen
                crop_buy_price = seeds[seed_list[crop_buy_choice-1]]["price"]
                print("You have ${}".format(game_vars["money"]))
                crop_buy_amount = int(input("How many do you wish to buy? "))

                #total_buy_price is the total price for the number of chosen crops
                total_buy_price = crop_buy_price * crop_buy_amount

                #Output if player has enough money to buy crops
                if game_vars["money"] >=  total_buy_price and (crop_buy_amount + bag_capacity <= 10) and crop_buy_amount > 0:
                    print("You bought {} {} seeds.".format(crop_buy_amount,seeds[seed_list[crop_buy_choice-1]]["name"]))
                    game_vars["money"] -= total_buy_price
                    #If there is already seeds of the chosen crop in the "bag"
                    if (seed_list[crop_buy_choice-1]) in game_vars["bag"]:
                        game_vars["bag"][seed_list[crop_buy_choice-1]] = game_vars["bag"][seed_list[crop_buy_choice-1]] + crop_buy_amount
                    #If the seeds of the chosen crop is not in the "bag"
                    else:
                        game_vars["bag"][seed_list[crop_buy_choice-1]] = crop_buy_amount
                    return game_vars["money"]

                #Additional feature: max seeds
                elif crop_buy_amount + bag_capacity > 10:
                    print("You can carry at most 10 seeds!")

                #To prevent user from buying negative crops
                elif crop_buy_amount < 0:
                    print("Invalid input")

                #Output if player does not have enough money to buy the crops
                elif game_vars["money"] < total_buy_price:
                    print("You can't afford that!")
            else:
                print("Invalid input")
                

        except (ValueError, IndexError):
            print("Invalid input")

        return crop_buy_choice


#----------------------------------------------------------------------
# draw_farm(farm, farmer_row, farmer_col)
#
#    Draws the farm
#    Each space on the farm has 3 rows:
#      TOP ROW:
#        - If a seed is planted there, shows the crop's abbreviation
#        - If it is the house at (2,2), shows 'HSE'
#        - Blank otherwise
#      MIDDLE ROW:
#        - If the player is there, shows X
#        - Blank otherwise
#      BOTTOM ROW:
#        - If a seed is planted there, shows the number of turns before
#          it can be harvested
#        - Blank otherwise
#----------------------------------------------------------------------
def draw_farm(farm, farmer_row, farmer_col):
    print("+-----+-----+-----+-----+-----+")
    for column in range(len(farm)):
            for i in range(3):
                for row in range(len(farm[column])):
                    print("|",end="")

                    #printing the top row
                    if i == 0:
                        if farm[column][row] == None:
                            print("{:^5}".format(""),end="")
                        elif farm[column][row][0] in seed_list:
                            print("{:^5}".format(farm[column][row][0]),end="")
                        elif farm[column][row] == "House":
                            print("{:^5}".format("HSE"),end="")

                    #printing middle row
                    elif i == 1:
                        if (farmer_col,farmer_row) == (column,row):
                            print("{:^5}".format("x"),end="")
                        else:
                            print("{:^5}".format(""),end="")

                    #printing bottom row
                    else:
                        if farm[column][row] == None or farm[column][row] == "House":
                            print("{:^5}".format(""),end="")
                        elif farm[column][row][0] in seed_list:
                            print("{:^5}".format(farm[column][row][1]),end="")
                print("|")

            print("+-----+-----+-----+-----+-----+")
            

#----------------------------------------------------------------------
# in_farm(game_vars, farm))
#
#    Handles the actions on the farm. Player starts at (2,2), at the
#      farmhouse.
#
#    Possible actions:
#    W, A, S, D - Moves the player
#      - Will show error message if attempting to move off the edge
#      - If move is successful, Energy is reduced by 1
#
#    P - Plant a crop
#      - Option will only appear if on an empty space
#      - Shows error message if there are no seeds in the bag
#      - If successful, Energy is reduced by 1
#
#    H - Harvests a crop
#      - Option will only appear if crop can be harvested, i.e., turns
#        left to grow is 0
#      - Option shows the money gained after harvesting
#      - If successful, Energy is reduced by 1
#
#    R - Return to town
#      - Does not cost energy
#----------------------------------------------------------------------
def in_farm(game_vars, farm, farmer_row, farmer_col):
    print("Energy: {}".format(game_vars["energy"]))
    print("[WASD] Move")

    #Find the number of seeds in the bag
    total_seed_count = 0
    for crop in game_vars['bag']:
        total_seed_count +=  game_vars["bag"][crop]

    if farm[farmer_col][farmer_row] == None and total_seed_count > 0:
        print("P)lant seed")

    try:
        if farm[farmer_col][farmer_row][0] in seed_list and farm[farmer_col][farmer_row][1] == 0:
            print("H)arvest {} for ${}".format(seeds[farm[farmer_col][farmer_row][0]]["name"],seeds[farm[farmer_col][farmer_row][0]]["crop_price"]))
    #TypeError: 'NoneType' object is not subscriptable, happens when None is passed through the if statement
    except TypeError:
        pass
    print("R)eturn to Town")

    in_farm_choice = input("Your choice? ").lower()
    exit_farm = False
    if in_farm_choice == "r":
        exit_farm = True
    else:
        if game_vars["energy"] > 0:
            #changing coordinates of player according to input (WASD)
            #move upwards
            if in_farm_choice == "w":
                if farmer_col != 0:
                    if game_vars["energy"] > 0:
                        farmer_col = farmer_col - 1
                        game_vars["energy"] -= 1
                    else:
                        print("You're too tired. You should get back to town.")
                else:
                    print("Sorry, you are not allowed to move up")
            
            #move downwards
            elif in_farm_choice == "s":
                if farmer_col < len(farm) - 1:
                    if game_vars["energy"] > 0:  
                        farmer_col = farmer_col + 1
                        game_vars["energy"] -= 1
                    else:
                        print("You're too tired. You should get back to town.")
                else:
                    print("Sorry, you are not allowed to move down")

            #move to the left
            elif in_farm_choice == "a":
                if farmer_row != 0:
                    if game_vars["energy"] > 0:  
                        farmer_row = farmer_row - 1
                        game_vars["energy"] -= 1
                    else:
                        print("You're too tired. You should get back to town.")
                else:
                    print("Sorry, you are not allowed to move left")

            #move to the right
            elif in_farm_choice == "d":
                if farmer_row < len(farm[0]) - 1:
                    if game_vars["energy"] > 0:  
                        farmer_row = farmer_row + 1
                        game_vars["energy"] -= 1
                    else:
                        print("You're too tired. You should get back to town.")
                else:
                    print("Sorry, you are not allowed to move right")

            #planting the seed
            elif in_farm_choice == "p" and farm[farmer_col][farmer_row] == None and total_seed_count > 0:
                #ask player for what seed to plant
                seed_bag_dict = {}
                #Printing seed menu for planting
                print("What do you wish to plant?")
                print("--------------------------------------------------------")
                print("    Seed              Days to Grow  Crop Price  Available")
                print("--------------------------------------------------------")
                #crop printing number is for printing crops, displaying "1)" if crop_printing_number = 1 and "2)" if crop_printing_number = 2 for example.
                crop_printing_number = 1

                for crop in game_vars['bag']:
                    if game_vars["bag"][crop] == 0:
                        pass
                    else:
                        print(" {}) {:<23}{:<13}{:<9}{:>4}".format(crop_printing_number,seeds[crop]["name"],seeds[crop]["growth_time"],seeds[crop]["crop_price"],game_vars["bag"][crop]))
                        seed_bag_dict[str(crop_printing_number)] = crop
                        crop_printing_number+=1

                print()
                print(" 0) Leave")
                print("-----------------------------------------------------")
                while True:
                    seed_choice = input("Your choice? ")
                    try:
                        if seed_choice == "0":
                            break
                
                        else:
                            farm[farmer_col][farmer_row] = [seed_bag_dict[seed_choice] , seeds[seed_bag_dict[seed_choice]]["growth_time"]]
                            #Deduct energy and seed
                            game_vars["energy"] -= 1
                            game_vars["bag"][seed_bag_dict[seed_choice]] -= 1
                            break
                    
                    except KeyError:
                        print("Invalid choice.")


            #Harvesting the seed
            #len(farm[farmer_col][farmer_row]) == 2 to make sure plot has a crop on it
            elif in_farm_choice == "h" and farm[farmer_col][farmer_row] is not None and farm[farmer_col][farmer_row] != "House":
                try:
                    if farm[farmer_col][farmer_row][1] == 0:
                        print("You harvest the {} and sold it for ${}!".format(seeds[farm[farmer_col][farmer_row][0]]["name"],seeds[farm[farmer_col][farmer_row][0]]["crop_price"]))
                        #add money earned to total cash
                        game_vars["money"] += seeds[farm[farmer_col][farmer_row][0]]["crop_price"]
                        #reset the plot to be empty
                        farm[farmer_col][farmer_row] = None
                        #deduct energy
                        game_vars["energy"] -= 1
                    else:
                        print("You can't harvest that.")
                #To prevent "TypeError: 'NoneType' object is not subscriptable"
                except TypeError:
                    print("You can't harvest that.")


            # output if the input is not valid
            else:
                print("Invalid choice.")
        else:
            #No more energy
            print("You're too tired. You should get back to town.")
        
    return farmer_row, farmer_col, exit_farm
    

#----------------------------------------------------------------------
# show_stats(game_vars)
#
#    Displays the following statistics:
#      - Day
#      - Energy
#      - Money
#      - Contents of Seed Bag
#----------------------------------------------------------------------
def show_stats(game_vars):
    print("+--------------------------------------------------+")
    print("| Day {:<12} Energy: {:<11}Money: ${:<5}|".format(game_vars["day"],game_vars["energy"],game_vars["money"]))
    crop_no_seed_count = 1

    #If game_vars["bag"] dictionary is empty, print you have no seeds
    if len(game_vars["bag"]) == 0:
        print("| {:<49}|".format("You have no seeds. "))
    else:

        for item in game_vars['bag']:
            #If dictionary for crop has no seeds
            if game_vars["bag"][item] == 0:
                #If crop_no_seed_count = len(game_vars['bag']), all crop dictionarys have zero seeds
                if crop_no_seed_count != len(game_vars['bag']):
                    crop_no_seed_count +=1
                else:
                    print("| {:<49}|".format("You have no seeds. "))
            else:
                print("| Your seeds:                                      |")
                for crop in game_vars['bag']:
                    #If statement to filter if number of seeds for a crop dictionary is 0, if so, do not print
                    if game_vars["bag"][crop] != 0:
                        print("|   {:<18}{:<29}|".format((seeds[crop]["name"] + ":"),game_vars["bag"][crop]))
                break
    print("+--------------------------------------------------+")


#----------------------------------------------------------------------
# end_day(game_vars)
#
#    Ends the day
#      - The day number increases by 1
#      - Energy is reset to 10
#      - Every planted crop has their growth time reduced by 1, to a
#        minimum of 0
#----------------------------------------------------------------------
def end_day(game_vars):
    game_vars["day"] += 1
    game_vars["energy"] = 10
    # for crop in farm:
    #     if crop[0] in seeds and crop[1] != 0:
    #         crop[1] -= 1
    for column in range(len(farm)):
        for row in range(len(farm[column])):
            #Prevent "TypeError: 'NoneType' object is not subscriptable"
            if farm[column][row] is not None:
                #reduce growth time by 1 when day has ended
                if farm[column][row][0] in seeds and farm[column][row][1] != 0:
                    farm[column][row][1] -= 1
    if game_vars["day"] != 21:
        print("It's a new day!")

    #Variable crop prices
    seeds["LET"]["crop_price"] = randint(1,5)
    seeds["POT"]["crop_price"] = randint(4,8)
    seeds["CAU"]["crop_price"] = randint(12,16)




#----------------------------------------------------------------------
# save_game(game_vars, farm)
#
#    Saves the game into the file "savegame.txt"
#----------------------------------------------------------------------
def save_game(game_vars, farm):
    with open("game_datafile.txt","w") as gamefile:
        game_variables_list = []
        farm_data_list = []
        variable_crop_price_list = []
        for variable in game_vars:
            #Loop to run through all seeds in Dict
            if variable == "bag":
                for seed in game_vars[variable]:
                    game_variables_list.append(str(game_vars[variable][seed])) 

            #save other game variables
            else:
                game_variables_list.append(str(game_vars[variable]))

        #Save farm
        for column in farm:
            for plot in column:
                if plot == None:
                    farm_data_list.append(" ")
                elif len(plot) == 2:
                    farm_data_list.append("{}.{}".format(plot[0],plot[1]))
                else:
                    farm_data_list.append(plot)

        #Save variable crop prices
        for crop in seeds:
            variable_crop_price_list.append(str(seeds[crop]["crop_price"]))
        
        gamefile.write(",".join(game_variables_list)  + "\n")
        gamefile.write(",".join(farm_data_list) + "\n")
        gamefile.write(",".join(variable_crop_price_list))

        


            

#----------------------------------------------------------------------
# load_game(game_vars, farm)
#
#    Loads the saved game by reading the file "savegame.txt"
#----------------------------------------------------------------------
def load_game(game_vars, farm):
    with open("game_datafile.txt","r") as gamefile:
        game_variables_list = (gamefile.readline()).strip().split(",")
        farm_list = (gamefile.readline()).strip().split(",")
        variable_crop_prices_list = (gamefile.readline()).strip().split(",")

        #converting farm data from csv format to nested list
        row_list = []
        count = 0
        for row in range(5):
            plot_list = []
            for plot in range(5):
                #If plot is blank
                if farm_list[plot + count * 5] == " " or farm_list[plot + count * 5] == "":
                    plot_list.append(None)
                #If plot has seed on it
                elif "." in farm_list[plot + count * 5]:
                    #To convert crop timer from string to integer
                    crop_info = ""
                    crop_info = farm_list[plot + count * 5].split(".")
                    crop_info = [crop_info[0],int(crop_info[1])]
                    plot_list.append(crop_info)
                #If plot is the plot with house on it
                elif farm_list[plot + count * 5] == "House":
                    plot_list.append("House")
            row_list.append(plot_list)
            count += 1
        
        #load game_vars
        var_count = 0
        for var in game_vars:
            #loop for seeds in bag
            if var == "bag":
                for seed in game_vars[var]:
                    game_vars[var][seed] = int(game_variables_list[var_count])
                    var_count += 1
            else:
                game_vars[var] = int(game_variables_list[var_count])
                var_count += 1

        #load variable crop prices
        crop_count = 0
        for crop in seeds:
            seeds[crop]["crop_price"] = int(variable_crop_prices_list[crop_count])
            crop_count += 1

        return row_list , game_vars
        



#----------------------------------------------------------------------
#    Main Game Loop
#----------------------------------------------------------------------

exit_game = False
main_menu_choice = ""
#While loop condition is so the loop continues if there is an invalid input, while loop breaks when there is a valid input
while True:
    print("----------------------------------------------------------")
    print("Welcome to Sundrop Farm!")
    print()
    print("You took out a loan to buy a small farm in Albatross Town.")
    print("You have 30 days to pay off your debt of $100.")
    print("You might even be able to make a little profit.")
    print("How successful will you be?")
    print("----------------------------------------------------------")
    print("1) Start a new game")
    print("2) Load your saved game")
    print()
    print("0) Exit Game")
    main_menu_choice = input("Your choice? ")

    if main_menu_choice == "1":
        break

    elif main_menu_choice == "2":
        try:
            farm , game_vars = load_game(game_vars,farm)
            break
        except IndexError:
            print("There is no save file yet.")


    elif main_menu_choice == "0":
        exit_game = True
        print("Goodbye!")
        break

    else:
        print("Invalid input")
# Write your main game loop here
farmer_row, farmer_col = (2,2)
# while True:
# draw_farm(farm, farmer_row, farmer_col)
while exit_game == False:
    if game_vars["day"] <= 20:
        town_choice = in_town(game_vars)
        if town_choice == "1":
            #Shop
            print("Welcome to Pierce's Seed Shop!")
            while True:
                shop_choice = in_shop(game_vars)
                if shop_choice == "0":
                    break

        elif town_choice == "2":
            #Farm
            #reset the player to be at house when entering farm
            farmer_col,farmer_row = 2,2
            exit_farm = False
            while exit_farm != True:
                draw_farm(farm, farmer_row, farmer_col)
                farmer_row, farmer_col, exit_farm = in_farm(game_vars,farm,farmer_row, farmer_col)

        #End day
        elif town_choice == "3":
            end_day(game_vars)

        #Save game
        elif town_choice == "9":
            save_game(game_vars,farm)

        #Exit game
        elif town_choice == "0":
            print("Goodbye!")
            break

        #If the input is not in choices
        else:
            print("Invalid input")

    else:
        if game_vars["money"] >= 100:
            print("You have ${} after 20 days.".format(game_vars["money"]))
            print("You paid off your debt of $100 and made a profit of ${}".format(game_vars["money"]-100))
            print("You win!")
                
            break
        else:
            print("You have ${} after 20 days.".format(game_vars["money"]))
            print("You did not pay off your debt. You lose. :(")
            break


    


