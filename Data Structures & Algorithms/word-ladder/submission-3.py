"""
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
                    
- quite a straight forward question, we just have to create thea adjacency list with this, then you will be okay right
- To do this we will create all forms of pattern with * then append to the dict 
- Then you will do the DFS


"""

from collections import deque, defaultdict
class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: List[str]) -> int:
        
        if endWord not in wordList:
            return 0

        mapping = defaultdict(list) # so this will have dict iwth list 

        # Add the begin word 
        for word in wordList:
            for i in range(len(word)):
                # Then we will create a pattern all forms of apttern her with teh word by using a wild card * 
                pattern = word[:i] + "*" + word[i + 1:]
                mapping[pattern].append(word)

        print(mapping) 


        # OKay we hav this mapping then we will do BFS, this ia graph probelem bacislalcy

        q = deque([beginWord])
        visited = set()
        visited.add(beginWord)

        count = 1

        while q:
            level_size = len(q)
            for _ in range(level_size):
                popped_word = q.popleft()
                # Then we see and play with this word which equals to the pattersn


                if popped_word == endWord:
                    print(popped_word)
                    return count
                # else this i snot visited then wad

                for i in range(len(popped_word)):
                    pattern = popped_word[:i] + "*" + popped_word[i + 1:]
                    
                    # Then we will wad here?
                    for word in mapping[pattern]:
                        if word not in visited:
                            q.append(word)
                            visited.add(word)

            count += 1

        return 0


