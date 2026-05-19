
def get_rounds(number):
    number2 = number + 1
    number3 = number2 + 1
    get_rounds = [number, number2, number3]
    return get_rounds

    pass


def concatenate_rounds(rounds_1, rounds_2):
    concatenate_rounds = rounds_1 + rounds_2
    return concatenate_rounds

    pass


def list_contains_round(rounds, number):
    return number in rounds

    pass


def card_average(hand):
    divisor = len(hand)
    card_suma = sum(hand)
    card_average = card_suma/divisor
    return card_average

    pass


def approx_average_is_average(hand):
    approx_average_metod1 = (hand[0] + hand[-1])/2
    approx_average_metod2 = hand[len(hand)//2]
    actualaverage = sum(hand)/len(hand)
    return approx_average_metod1 == actualaverage or approx_average_metod2 == actualaverage

    pass


def average_even_is_average_odd(hand):
    average_odd = hand[1::2]
    average_even = hand[0::2]
    averageact_odd = sum(average_odd)/len(average_odd)
    averageact_even = sum(average_even)/len(average_even)
    return averageact_even == averageact_odd

    pass


def maybe_double_last(hand):
    if hand[-1] == 11:
        hand[-1]*= 2
        return hand
    else:
        return hand

    pass
