class PrefixTree:
    def __init__(self):
        self.end = False
        self.children = [None] * 26

class WordDictionary:

    def __init__(self):
        self.trie = PrefixTree()

    def addWord(self, word: str) -> None:
        curr = self.trie
        for c in word:
            i = ord(c) - ord("a")
            if curr.children[i] is None:
                curr.children[i] = PrefixTree()
            curr = curr.children[i]
        
        curr.end = True

    def search(self, word: str) -> bool:

        def dfs(i, node):
            curr = node
            for index in range(i, len(word)):
                if word[index] == ".":
                    for child in curr.children:
                        if child and dfs(index + 1, child):
                            return True
                    return False
                else:
                    index = ord(word[index]) - ord("a")
                    if curr.children[index] is None:
                        return False
                    curr = curr.children[index]
        
            return curr.end
        
        return dfs(0, self.trie)