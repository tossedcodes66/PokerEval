def EvalStrength(cards):
    (
        rank_count,
        suit_ranks,
        sorted_ranks,
        unique_ranks
    ) = AnalyseCards(cards)

    pairs, trips, quads = AnalyseRanks(rank_count)
    flush_ranks = FindFlushRanks(suit_ranks)

    #Straight flush scores
    score = StraightFlush(flush_ranks)
    if score: 
        return 9 * 10 ** 10 + score

    #FourOfAKind scores
    score = FourOfAKind(quads, sorted_ranks)
    if score:
        return 8 * 10 ** 10 + score

    #Full house score
    score = FullHouse(trips, pairs)
    if score:
        return 7 * 10 ** 10 + score

    #Flush score
    score = Flush(flush_ranks)
    if score:
        return 6 * 10 ** 10 + score

    #Straight score
    score = Straight(unique_ranks)
    if score:
        return 5 * 10 ** 10 + score

    #Triple score
    score = Triple(trips, sorted_ranks)
    if score:
        return 4 * 10 ** 10 + score

    #Two Pair or Pair score (hand return value in function called)
    score = PairAndTwoPair(pairs, sorted_ranks)
    if score:
        return score

    return (1 * 10 ** 10 + HighCard(unique_ranks))       

#Mother of all reusable functions
def AnalyseCards(cards):
    rank_count = {}
    suit_ranks = {}
    sorted_ranks = []

    for card in cards:
        value = card.value
        suit = card.suit

        # Count each numeric rank
        rank_count[value] = (
            rank_count.get(value, 0) + 1
        )

        # Store ranks by suit
        if suit not in suit_ranks:
            suit_ranks[suit] = []

        suit_ranks[suit].append(value)

        # Build rank list
        sorted_ranks.append(value)

    sorted_ranks.sort(reverse=True)

    unique_ranks = UniqueRanks(sorted_ranks)

    return (
        rank_count,
        suit_ranks,
        sorted_ranks,
        unique_ranks
    )

#Reusable function to sort ranks
def SortedRanks(cards):
    ranks = []

    for card in cards:
        ranks.append(card.value)

    ranks.sort(reverse=True)

    return ranks

#Helper function to reduce duplicate work
def UniqueRanks(sorted_ranks):
    unique_ranks = []
    previous_rank = None

    for rank in sorted_ranks:
        if rank != previous_rank:
            unique_ranks.append(rank)
            previous_rank = rank

    return unique_ranks

#Reusable function to check for straight
def FindStraight(unique_ranks):
    ranks = unique_ranks

    if ranks and ranks[0] == 14:
        ranks = ranks + [1]

    consecutive = 1

    for i in range(1, len(ranks)):
        if ranks[i] == ranks[i - 1] - 1:
            consecutive += 1

            if consecutive == 5:
                return ranks[i - 4:i + 1]
        else:
            consecutive = 1

    return []

#Returns points for high cards
def HighCard(unique_ranks):
    return (
        unique_ranks[0] * 1* 10 ** 8 +
        unique_ranks[1] * 1000000 +
        unique_ranks[2] * 10000 +
        unique_ranks[3] * 100 +
        unique_ranks[4]
    )

#Returns points for straights
def Straight(unique_ranks):
    straight_cards = FindStraight(unique_ranks)

    if not straight_cards:
        return 0

    return straight_cards[0]

#------------------------------------#
# Rank count based scoring functions #
#------------------------------------#

#Reusable function to count ranks
def RankCount(cards):
    rank_count = {}

    for card in cards:
       value = card.value
       rank_count[value] = \
        rank_count.get(value, 0) + 1

    return rank_count

#Analyse ranks helper function to improve rank-related hands
def AnalyseRanks(rank_count):

    pairs = []
    trips = []
    quads = []

    for rank, count in rank_count.items():

        if count == 2:
            pairs.append(rank)
        elif count == 3:
            trips.append(rank)
        elif count == 4:
            quads.append(rank)


    pairs.sort(reverse=True)
    trips.sort(reverse=True)
    quads.sort(reverse=True)

    return pairs, trips, quads

#Return score for four of a kind
def FourOfAKind(quads, sorted_ranks):

    if not quads:
        return 0

    quad_rank = quads[0]

    for rank in sorted_ranks:
        if rank != quad_rank:
            return quad_rank * 100 + rank

    return 0

#Returns points for triples
def Triple(trips, sorted_ranks):

    if not trips:
        return 0

    trips_rank = trips[0]

    kickers = []

    for rank in sorted_ranks:

        if rank != trips_rank:
            kickers.append(rank)
        
        if len(kickers) == 2:
            break

    return (
        trips[0] * 10000 +
        kickers[0] * 100 +
        kickers[1]
    )

#Returns points for full house
def FullHouse(trips, pairs):

    if len(trips) >= 2:
        return trips[0] * 100 + trips[1]
    
    if len(trips) == 1 and pairs:
        return trips[0] * 100 + pairs[0]

    return 0

#Return points for pair and two pairs
def PairAndTwoPair(pairs, sorted_ranks):
    # Two pair
    if len(pairs) >= 2:
        high_pair = pairs[0]
        low_pair = pairs[1]

        for rank in sorted_ranks:
            if rank != high_pair and rank != low_pair:
                return (
                    3* 10 ** 10 +
                    high_pair * 10000 +
                    low_pair * 100 +
                    rank
                )

    # One pair
    elif len(pairs) == 1:
        pair_rank = pairs[0]
        kickers = []

        for rank in sorted_ranks:
            if rank != pair_rank:
                kickers.append(rank)

                if len(kickers) == 3:
                    break

        return (
            2* 10 ** 10 +
            pair_rank * 1000000 +
            kickers[0] * 10000 +
            kickers[1] * 100 +
            kickers[2]
        )

    return 0

#------------------------------------#
# Suit based scoring functions       #
#------------------------------------#

#Helper function for flushes
def FindFlushRanks(suit_ranks):
    for ranks in suit_ranks.values():
        if len(ranks) >= 5:
            ranks.sort(reverse=True)
            return ranks

    return []

#Return score for straight flush
def StraightFlush(flush_ranks):
    if not flush_ranks:
        return 0

    straight_flush = FindStraight(flush_ranks)

    if not straight_flush:
        return 0

    return straight_flush[0]

#Return score for flush
def Flush(flush_ranks):
    if not flush_ranks:
        return 0

    return (
        flush_ranks[0] * 1* 10 ** 8 +
        flush_ranks[1] * 1000000 +
        flush_ranks[2] * 10000 +
        flush_ranks[3] * 100 +
        flush_ranks[4]
    )