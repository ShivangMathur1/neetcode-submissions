class PrefixTree:

    def __init__(self):
        self.trie = [False, [None] * 26]

    def insert(self, word: str) -> None:
        curr = self.trie
        for i in word:
            index = ord(i) - ord("a")
            if curr[1][index] is None:
                curr[1][index] = [False, [None] * 26]
            curr = curr[1][index]
        
        curr[0] = True


    def search(self, word: str) -> bool:
        curr = self.trie
        for i in word:
            index = ord(i) - ord("a")
            if curr[1][index] is None:
                return False
            curr = curr[1][index]
        return curr[0]

    def startsWith(self, prefix: str) -> bool:
        curr = self.trie
        for i in prefix:
            index = ord(i) - ord("a")
            if curr[1][index] is None:
                return False
            print(curr[1][index])
            curr = curr[1][index]
        return True
        