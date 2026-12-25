class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: List[str]) -> int:
        if endWord not in wordList:
            return 0 #basic edge case guard

        # Map each 1-char wildcard pattern to all matching words
        #"*at" -> ["bat"], "ba*" -> ["bat", "bag"], "*ag" -> ["bag", "sag", "dag"]
        neighbors = defaultdict(list)
        for word in wordList:
            for i in range(len(word)):
                pattern = word[:i] + "*" + word[i + 1:]
                neighbors[pattern].append(word)

        #BFS from beginWord to endWord
        visited = set([beginWord])
        q = deque([beginWord])
        res = 1

        while q:
            for _ in range(len(q)):
                word = q.popleft()
                if word == endWord:
                    return res

                for i in range(len(word)):
                    pattern = word[:i] + "*" + word[i + 1:]
                    for next_word in neighbors[pattern]:
                        if next_word not in visited:
                            visited.add(next_word)
                            q.append(next_word)
            res += 1

        return 0