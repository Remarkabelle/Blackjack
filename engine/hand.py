CARD_VALUES = {
    '2': 2, '3': 3, '4': 4, '5': 5, '6': 6,
    '7': 7, '8': 8, '9': 9, '10': 10,
    'J': 10, 'Q': 10, 'K': 10, 'A': 11
}

def hand_value(cards):
    total = 0
    aces = 0

    for card in cards:
        total += CARD_VALUES[card]
        if card == 'A':
            aces += 1

    while total > 21 and aces > 0:
        total -= 10
        aces -= 1

    return total

def is_soft(cards):
    total = 0
    aces = 0

    for card in cards:
        total += CARD_VALUES[card]
        if card == 'A':
            aces += 1

    return aces > 0 and total <= 21

def is_bust(cards):
    return hand_value(cards) > 21

def is_blackjack(cards):
    return len(cards) == 2 and hand_value(cards) == 21