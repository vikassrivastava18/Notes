import random

class Card:
    """Represents a standard playing card."""
    suit_names = ["Clubs", "Diamonds", "Hearts", "Spades"]
    rank_names = [None, 'Ace', '2', '3', '4', '5', '6', '7', '8', '9', '10', "Jack", "Queen", "King", "Ace"]

    def __init__(self, suit, rank):
        self.suit = suit
        self.rank = rank

    def __str__(self) -> str:
        rank_name = Card.rank_names[self.rank]
        suit_name = Card.suit_names[self.suit]
        return f"{rank_name} of {suit_name}"

    def to_tuple(self):
        return (self.suit, self.rank)

    def __eq__(self, other):
        return self.to_tuple() == other.to_tuple() 

    def __lt__(self, other)-> bool:
        return self.to_tuple() < other.to_tuple()


print(Card.suit_names)
print(Card.rank_names)

queen = Card(1, 12)
print(queen.suit, queen.rank)
print(queen)

queen2 = Card(1, 12)
print(queen < queen2)

six = Card(1, 6)


class Deck:
    def __init__(self, cards):
        self.cards = cards

    @staticmethod
    def make_cards():
        cards = []
        for suit in range(4):
            for rank in range(2, 15):
                card = Card(suit, rank)
                cards.append(card)
        return cards

    def take_card(self):
        return self.cards.pop()

    def put_card(self, card):
        self.cards.append(card)

    def shuffle(self):
        random.shuffle(self.cards)

    def sort(self):
        self.cards.sort()

    def move_cards(self, other, count):
        for i in range(count):
            card = self.take_card()
            other.put_card(card)

    def __str__(self):
        result = []
        for card in self.cards:
            result.append(str(card))
        return "\n".join(result)

cards = Deck.make_cards()
deck = Deck(cards)
print(len(deck.cards))
# print(deck)

small_deck = Deck([six, queen])
print(small_deck)

card = deck.take_card()
print(card)
deck.put_card(card)
print(len(deck.cards))

deck.shuffle()
for card in deck.cards[:4]:
    print(card)

deck.sort()
for card in deck.cards[:4]:
    print(card)


class Hand(Deck):
    def __init__(self, label=''):
        self.label = label
        self.cards = []

hand = Hand('---Player 1---')
# print(hand.label)
# print(hand.cards)

card = deck.take_card()
hand.put_card(card)
# print(hand)

cards = Deck.make_cards()
deck = Deck(cards)
hand = Hand("Player 2")
deck.move_cards(hand, 10)
print("---------Cards for player 2---------")
print(hand)