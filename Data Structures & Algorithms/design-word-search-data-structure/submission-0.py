class WordDictionary:

    def __init__(self):
        self.trie = dict()

    def addWord(self, word: str) -> None:
        curr = self.trie
        for i, c in enumerate(word):
            if c not in curr:
                curr[c] = [dict(), False]
            
            if i == len(word) - 1:
                # last char
                curr[c][1] = True
            
            curr = curr[c][0]
        

    def search(self, word: str) -> bool:
        def dfs(curr, subWord):
            if word == 'b..':
                print('curr: {}, subWord: {}'.format(curr, subWord))
            for i, c in enumerate(subWord):
                if c != ".":
                    if c not in curr:
                        if word == 'b..':
                            print('return False')
                        return False
                    if i == len(subWord) - 1 and curr[c][1]:
                        if word == 'b..':
                            print('return True')
                        return True
                    curr = curr[c][0]
                else:
                    res = []
                    if word == 'b..':
                        print('GO THROUGH: {}'.format(curr.keys()))
                    for k, v in curr.items():
                        if word == 'b..':
                            print('--> CALL DFS: {}, k: {}, sub: {}, nsub: {}'.format(curr, k, subWord, subWord[i+1:]))
                        res.append(dfs(curr, k+subWord[i+1:]))
                    if word == 'b..':
                        print('-->res: {}'.format(res))
                    return any(res)
                    curr = curr[c][0]
            return False
        
        return dfs(self.trie, word)
            




            