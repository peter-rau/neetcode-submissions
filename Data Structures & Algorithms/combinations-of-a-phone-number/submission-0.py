class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        nMap = {
            '2': ['a', 'b', 'c'],
            '3': ['d', 'e', 'f'],
            '4': ['g', 'h', 'i'],
            '5': ['j', 'k', 'l'],
            '6': ['m', 'n', 'o'],
            '7': ['p', 'q', 'r', 's'],
            '8': ['t', 'u', 'v'],
            '9': ['w', 'x', 'y', 'z']
        }

        queue = deque()

        for c in digits:
            popLen = len(queue)

            if popLen == 0:
                for c in nMap[c]:
                    queue.append(c)
            else:
                for pi in range(popLen):
                    s = queue.popleft()
                    for cc in nMap[c]:
                        queue.append(s + cc)
        
        return [i for i in queue]
                