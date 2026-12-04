class Solution:
    def isNStraightHand(self, hand: List[int], groupSize: int) -> bool:
        freqs = [0] * 1001
        for h in hand:
            freqs[h] += 1

        count = len(hand)
        if count % groupSize != 0:
            return False
        if groupSize == 1:
            return True

        currMin = 0
        while count > 0:

            # find min freq
            i = currMin
            while not freqs[i]:
                i += 1

            for j in range(i, i + groupSize):
                if not freqs[j]:
                    return False
                freqs[j] -= 1
            
            count -= groupSize
            if freqs[i] == 0:
                currMin = i + 1
            else:
                currMin = i

        return True
        