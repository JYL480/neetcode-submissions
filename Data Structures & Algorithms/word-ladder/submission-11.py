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

26/12
- Urmm, we have to do some bfs with this yah 
- We have to create a adjacecy list, with the words all possible words
- That's the mafan thing....
- Then we will do the bfs because we want to find the min, so it beteer to serach slowly;....


"""
from collections import defaultdict, deque

class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: List[str]) -> int:
        graph = defaultdict(list) 

        # Then I have to create ths 
        seen = set()
        if endWord not in wordList:
            return 0

        for word in wordList:
            for i in range(len(word)):
                pattern = word[:i] + "*" + word[i + 1:]
                # Shoudl be like that 
                graph[pattern].append(word)

        print(graph)

        # okay now i have the graph, i will bfs
        q = deque([beginWord])
        count = 1
        while q:
            level_size = len(q)
            for _ in range(level_size):
                word = q.popleft()
                
                # if not that we add it to seen 
                # Then we see what is in the mapping 
                for i in range(len(word)):
                    pattern = word[:i] + "*" + word[i + 1:]
                    nei_list = graph[pattern]
                    
                    print(pattern, nei_list)
                    for nei_word in nei_list:
                    # We check here whether it equals to what we want?
                        if nei_word == endWord:
                            count += 1
                            return count
                        
                        # else then 
                        if nei_word not in seen:
                            seen.add(nei_word)
                            q.append(nei_word)
            count += 1

        return 0




















