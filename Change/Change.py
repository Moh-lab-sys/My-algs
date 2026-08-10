#Given a list of coins with different values(e.g. [1, 2, 5, 10, 12, 25])
#write a function to find the minimum number of coins needed to make a given amount of money.
#e.g. make_change(15) should return 2: [5,10]

from json.encoder import INFINITY


def make_change_Iterative(amount, coins):
    
    min_coins = INFINITY
    coins.sort(reverse=True)
    # print(coins)-for debugging
    winner = []
    
    for i in range(len(coins)):
        candidate = 0
        change = []
        for coin in coins[i:]:
            candidate+=coin
            change.append(coin)
            if (candidate == amount and len(change) < min_coins):
                min_coins = len(change)
                winner = change
            elif(candidate < amount):
                continue
            else:
                change.pop()
                candidate -= coin
                continue
    return min_coins, winner



print(make_change_Iterative(15, [1, 2, 5, 10, 12, 25]))

def make_change_Recursive(amount, coins, index, size_of_winner, sumI, sumE, min_coins):

    if(index == -1):
        return min_coins
    sumE = sumI
    sumI+=coins[index]
    size_of_winner+=1

    if(sumI == amount and size_of_winner < min_coins):
        min_coins = size_of_winner
    if(sumE == amount and size_of_winner-1 < min_coins):
        min_coins = size_of_winner

    candiadate1 = make_change_Recursive(amount, coins, index-1, size_of_winner, sumI, sumE, min_coins)
    candidate2 = make_change_Recursive(amount, coins, index-1, size_of_winner-1, sumI, sumE, min_coins)


    
    return min(min_coins, candiadate1, candidate2)

print(make_change_Recursive(15, [1, 2, 5, 10, 12, 25], 5-1, 0, 0, 0, INFINITY))