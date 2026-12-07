class Solution:
    def minimumBuckets(self, hamsters: str) -> int:
        
        buckets = [False] * len(hamsters)
        count = 0

        for i, h in enumerate(hamsters):
            if h == "H":
                
                if (i > 0 and buckets[i-1]) or (i < len(hamsters)-1 and buckets[i+1]):
                    continue

                if i < len(hamsters)-1 and hamsters[i+1] == ".":
                    buckets[i+1] = True
                    count += 1

                elif i > 0 and hamsters[i-1] == ".":
                    buckets[i-1] = True
                    count += 1

                else:
                    return -1

        return count
