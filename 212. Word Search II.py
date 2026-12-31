class TrieNode:
    def __init__(self):
        self.HM = {}
        self.is_end = False

class Trie:
    def __init__(self):
        self.new_node = TrieNode()

    def insert(self, words: list[str]):
        for w in words:
            curr_node = self.new_node
            for char in w:
                if char not in curr_node.HM:
                    curr_node.HM[char] = TrieNode()
                curr_node = curr_node.HM[char]
            curr_node.is_end = True

class Solution:
    def findWords(self, board: list[list[str]], words: list[str]) -> list[str]:
        rows = len(board)
        cols = len(board[0])
        words_lst = []
        match_str = ""
        visited = set()
        trie = Trie()
        trie.insert(words)

        def dfs(r, c, node):
            nonlocal match_str
            if r < 0 or r >= rows or c < 0 or c >= cols or (r, c) in visited:
                return False

            if board[r][c] not in node.HM:
                return False

            nxt_node = node.HM[board[r][c]]
            match_str += board[r][c]
            visited.add((r, c))

            if nxt_node.is_end:
                if match_str not in words_lst:
                    words_lst.append(match_str)

            dfs(r + 1, c, nxt_node)
            dfs(r - 1, c, nxt_node)
            dfs(r, c + 1, nxt_node)
            dfs(r, c - 1, nxt_node)

            visited.remove((r, c))
            match_str = match_str[:-1]
            return False

        for i in range(rows):
            for j in range(cols):
                dfs(i, j, trie.new_node)

        return words_lst
