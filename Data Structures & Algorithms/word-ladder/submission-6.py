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
        
        # wtf is this ? Word ladder game right, we have to find the different permutaiton type shit,.....
        # THis we know is a graph problem and that this is we need to use bfs to traverse this graph
        # we need toc reat ethe map first, then it should be easy after 

        # We will use some default dict for this 

        if endWord not in wordList:
            return 0
        mapping = defaultdict(list) # LOL take note 

        

        for word in wordList:
            for i in range(len(word)):
                pattern = word[:i] + "*" + word[i + 1:]
                mapping[pattern].append(word)

        print(mapping)

        # Now we have this we can create the bfs to count .....
        q = deque([beginWord])
        count = 1
        seen = set()
        # seen.add(beginWord)
        while q:
            level_size = len(q)
            # print(q)
            
            for _ in range(level_size):
                popped_word = q.popleft()
                # Tehn we will play with the popped word # With the differnt epattern s
                if popped_word == endWord:
                    return count

                for i in range(len(popped_word)):
                    pattern = popped_word[:i] + "*" + popped_word[i + 1:]
                    distance_1_word_list = mapping[pattern]
                    print(distance_1_word_list)
                    for word_list in distance_1_word_list:
                        if word_list not in seen:
                            q.append(word_list)
                            seen.add(word_list)
                
            
            count += 1

        return 0














