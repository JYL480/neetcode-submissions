from collections import deque
class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: List[str]) -> int:
        
        if endWord not in wordList:
            return 0
        # add the begine word

        mapping = collections.defaultdict(list)
        # Then minimum edit distance == 1 how?

        for word in wordList:
            for i in range(len(word)):
                pattern = word[:i] + "*" + word[i + 1:]
                mapping[pattern].append(word)
        print(mapping)

        q = deque([beginWord]) # I guess you pass in te count and the first word

        visited = set()
        visited.add(beginWord)
        
        count = 1
        while q:
            level_size = len(q)
            
            for _ in range(level_size):
                popped_word = q.popleft()
                # I will add the word adt the end
                if popped_word == endWord:
                    return count
                for i in range(len(popped_word)):
                    pattern = popped_word[:i] + '*' + popped_word[i + 1:]

                    for neiword in mapping[pattern]:
                        if neiword not in visited:
                            q.append(neiword)
                            visited.add(neiword)
            count += 1

        return 0
                    





