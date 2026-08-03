class PrefixTree:

    def __init__(self):
        self.trie = dict()

    def insert(self, word: str) -> None:
        curr = self.trie
        for i, c in enumerate(word):
            if c not in curr:
                curr[c] = [dict(), False]
            if i == len(word) - 1:
                curr[c][1] = True
            curr = curr[c][0]
            

    def search(self, word: str) -> bool:
        curr = self.trie
        for i, c in enumerate(word):
            if c not in curr:
                return False
            
            if i == len(word) - 1 and c and curr[c][1]:
                return True
            curr = curr[c][0]
        return False
        

    def startsWith(self, prefix: str) -> bool:
        curr = self.trie
        for i, c in enumerate(prefix):
            if c not in curr:
                return False
            curr = curr[c][0]
        return True

        
        