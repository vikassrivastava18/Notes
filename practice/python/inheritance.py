import random

class Card:
    """Represents a standard playing card."""
    suit_names = ["Clubs", "Diamonds", "Hearts", "Spades"]
    rank_names = [None, 'Ace', '2', '3', '4', '5', '6', '7', '8', 
                  '9', '10', "Jack", "Queen", "King", "Ace"]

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
    """Represents a deck of cards"""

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


class BridgeHand(Hand):
    """Represens a bridge hand."""

    hcp_dict = {
        "Ace": 4,
        "King": 3,
        "Queen": 2,
        "Jack": 1
    }

    def high_car_point_count(self):
        count = 0
        for card in self.cards:
            rank_name = Card.rank_names[card.rank]
            score = BridgeHand.hcp_dict.get(rank_name, 0)
            count += score
        return count

rank = 13
rank_name = Card.rank_names[rank]
# print(rank_name)
score = BridgeHand.hcp_dict.get(rank_name, 0)
print(rank_name, score)


hand = BridgeHand("Player 2")

deck.shuffle()
deck.move_cards(hand, 5)
print()
print(hand)
print(hand.high_car_point_count())


class Trick(Deck):
    """Represents a trick in contract bridge"""
    
    def find_winner(self):
        suit = self.cards[0].suit
        index, card = 0, self.cards[0]
        
        for i, c in enumerate(self.cards):
            if c.suit == suit and c.rank > card.rank:
                index = i
                card = c
        return index

cards = [Card(1, 3),
         Card(1, 10),
         Card(1, 12),
         Card(2, 13)]
trick = Trick(cards)
print(trick.find_winner())


class PokerHand(Hand):
    """Represents a poker hand."""
    def get_suit_count(self):
        suits_dict = {}

        for card in self.cards:
            suits_dict[card.suit] = suits_dict.get(card.suit, 0) + 1
        return suits_dict

    def get_rank_count(self):
        rank_dict = {}

        for card in self.cards:
            rank_dict[card.rank] = rank_dict.get(card.rank, 0) + 1

        return rank_dict

    def has_flush(self):
        suits_count = self.get_suit_count()
        return any([val >=5 for val in suits_count.values()])

    def has_straight(self):
        self.cards.sort()
        for i in range(0, len(self.cards)-5):
            cards_set = self.cards[i:i+5]
            cards_rank = [card.rank for card in cards_set]

            first_rank = cards_set[0].rank
            consecutive_ranks = [rank for rank in range(first_rank, first_rank + 5)]
            if cards_rank == consecutive_ranks:
                print("Found stright: ", cards_rank)
                return True
        return False

    def has_pair(self):
        rank_count = self.get_rank_count()
        return any([count >= 2 for count in rank_count.values()])

    def house_full(self):
        rank_count = self.get_rank_count()
        three_key = None 
        for rank in rank_count:
            if rank_count[rank] == 3:
                three_key = rank
                break
        if three_key is not None:
            for rank in rank_count:
                if rank_count[rank] == 2:
                    print("Ranks: ", rank_count)
                    return True
        print("Ranks: ", rank_count)
        return False

# print("----Check housefull----")
# for i in range(10):
#     cards = Deck.make_cards()
#     deck = Deck(cards)
#     deck.shuffle()
#     hand = PokerHand("Poker player 1")
#     deck.move_cards(hand, 10)
#     print(hand.house_full())

# print([1,2,3] == [1,2,3,4,5][:3])
            
# cards = Deck.make_cards()
# deck = Deck(cards)
# # deck.shuffle()
# hand = PokerHand("Poker player 1")
# deck.move_cards(hand, 5)
# print(hand.has_pair())
# print(hand)
# hand.put_card(Card(1, 10))
# print(hand.has_pair())
# print(hand)


class Kangaroo:
    """A Kangaroo is a marsupial."""
    
    def __init__(self, name, contents=[]):
        """Initialize the pouch contents.

        name: string
        contents: initial pouch contents.
        """
        self.name = name
        self.contents = contents

    def __str__(self):
        """Return a string representaion of this Kangaroo.
        """
        t = [ self.name + ' has pouch contents:' ]
        for obj in self.contents:
            s = '    ' + object.__str__(obj)
            t.append(s)
        return '\n'.join(t)

    def put_in_pouch(self, item):
        """Adds a new item to the pouch contents.

        item: object to be added
        """
        self.contents.append(item)

class Kangaroo:
    """A Kangaroo is a marsupial."""

    def __init__(self, name, contents=None) -> None:
        """Initialize the pouch contents.

        name: string
        contents: initial pouch contents
        """
        self.name = name
        if not contents is None:
            self.contents = contents
        else:
            self.contents = []

    def __str__(self):
        t = [self.name + ' has pouch contents: ']
        for obj in self.contents:
            s = '   ' + object.__str__(obj)
            t.append(s)
        return '\n'.join(t)

    def put_in_pouch(self, item):
        self.contents.append(item)

kanga = Kangaroo("Kanga")
roo = Kangaroo("Roo")

kanga.put_in_pouch("wallet")
kanga.put_in_pouch("car keys")

print(kanga)
print(roo)