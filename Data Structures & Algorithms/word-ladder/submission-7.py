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
        
        # okay waht now?
        # Word ladder?
        graph = defaultdict(list)
        # We have to create a the graph then we will bfs....

        for word in wordList:
            for i, char in enumerate(word):
                pattern = word[:i] + "*" + word[i + 1:]
                graph[pattern].append(word)
        print(graph)

        #okay now that we have this, we are doing what?
        # we have to do some BFS 
        count = 1

        q = deque([beginWord])
        seen = set()
        seen.add(beginWord)
        while q:
            level_size = len(q)
            for _ in range(level_size):
                # we will go thorug the adajacey list, we cannot have seen words right prob 
                word_pop = q.popleft()
                # THne we will end it, if we reach the end?
                if word_pop == endWord:
                    return count
                print(word_pop)

                for i in range(len(word_pop)):
                    pattern = word_pop[:i] + "*" + word_pop[i + 1:]
                    list_words = graph[pattern]
                    print(pattern)
                    print(list_words)
  
                    for word_in_list in list_words:
                        print(word_in_list)
                        if word_in_list not in seen:
                            q.append(word_in_list)
                            seen.add(word_in_list)
            count += 1
        return 0







