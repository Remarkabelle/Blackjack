RANKS = ['2', '3', '4' , '5', '6', '7', '8', '9', '10', 'J', 'Q', 'K', 'A' ]

class Deck:
    def __init__(self, num_decks=6):
        self.num_decks = num_decks
        self.reset()

    def reset(self):
        self.remaining = {}
        for rank in RANKS:
            self.remaining[rank] = 4 * self.num_decks

    def remove_card(self, rank):
        if self.remianing.get(rank, 0) > 0:
            self.remaining[rank] -= 1

    def cards_remaining(self):
        return sum(self.remaining.values())

    def probability(self,rank):
        total = self.cards_remaining()
        if total ==0:
            return 0
        return self.remaining[rank] / total

    def all_probabilities(self):
        return {rank: self.probability(rank) for rank in RANKS}