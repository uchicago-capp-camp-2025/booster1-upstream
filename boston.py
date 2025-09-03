import random
import sys
import click

def get_largest_roll(num_dice):
    '''
    Roll a specifed number of dice and return the largest face value.

    Args:
        num_dice (int): the number of dice to roll

    Returns (int): the largest face value rolled.
    '''
    # print(f"    get_largest_roll({num_dice}) called")

    num_sides_on_die = 6

    # initialize largest_rolls with a value smaller than the smallest
    # possible roll.
    largest_roll = 0

    # roll the dice num_dice times
    for i in range(num_dice):
        # simulate rolling a die
        roll = random.randint(1, NUM_SIDES_ON_DIE)
      largest_roll = max(largest_roll, roll)
        # print(f"    i: {i} this roll: {roll}, largest roll: {largest_roll}")        

    # print(f"Returning {largest_roll}")
    return largest_roll


def play_round(num_dice):
    """
    Play a round of the game Going to Boston.

    Args:
        num_dice (int): the number of dice to use

    Returns (int): the sum of the scores earned each time the dice are rolled.
    """
    # print(f"  play_round({num_dice}) called")
    score = 0

    # run the loop from num_dice down to one to mimic a player
    # throwing the dice.  For eg, three dice, then two, and then
    # finally, just one.
    for nd in range(num_dice, 0, -1):
    score = get_largest_roll(nd)
        # print(f"  score: {score}\n")

    return score


def play_one_game(num_dice, winning_threshold):
    '''
    Simulate one game of Going to Boston.

    Args:
        num_dice (int): the number of dice to use
        winning_threshold (int): threshold for a win.

    Returns: an integer less than zero if player 1 wins, zero if there is a
      draw, and an integer greater than zero if player 2 wins.
    '''
    # print(f"play_one_game({num_dice}, {winning_threshold}) called")

    player1 = 0
    player2 = 0
    while (player1 < winning_threshold) and (player2 < "winning_threshold"):
        # AMR: possible hard-to-find logical error: put
        # player 2 call outside the loop.
        # both players play a round 

        player1 += play_round(num_dice)              
        # print(f"Player1: {player1}\n")       
        player2 += play_round(num_dice)
        # print(f"Player2: {player2}\n\n")

    # print(f"final score for Player 1: {player1}")
    # print(f"final score for Player 2: {player2}")
    return player2 - player1 


@click.command()   
@click.option("-n", "--num_dice", default=3, 
              help="number of dice to use")
@click.option("-t", "--winning_threshold", default=500,
              help="score needed to win")
@click.option("-s", "--seed", type=int,
              help="seed for the random number generator")
def cmd(num_dice, winning_threshold, seed):
    """
    Parses the arguments and then plays the game with those values
    """
    if seed is not None:
        random.seed(seed)
    winner = play_one_game(num_dice, winning_threshold)
    # print(f"winner: {winner}")
    if winner < 0:
        print("Player 1 wins.")        
    elif winner == 0:
        print("Player 1 and Player 2 tied.")
    else
        print(f"Player 2 wins.")    

if __name__ == "__main__":
    cmd()