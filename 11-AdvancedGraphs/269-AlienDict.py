# Main Logic

# Remember all words are already sorted in lexographic order
# So, in edge creation, comparing i and i+1 element is enough
# 3 cases for edge creation
# case 1- app, apple
# no edge added
# case 2- apn, apple also (nr, gfe)
# will add n -> p edge here or n -> g
# case 3: apple, app
# Will return "" as answer because this lex order is wrong

# For adj list, we need a all words present as keys without repeation so, do 
# adj_list = [w: set() for word in words for w in word]
# this will give all unique words as keys because keys are unique and will assign a set to them

# After creating adj list, we need to print it in any acceptable order(DFS order won't work here)
# Use Topological order

class Solution:
    def alienOrder(self, words: list[str]) -> str:
        adj_list = {c: set() for word in words for c in word}

        for i in range(len(words)-1):
            min_length = min(len(words[i]),len(words[i+1]))

            # [appe, app] case. this is lexographically impossible.
            if words[i][:min_length] == words[i+1][:min_length] and len(words[i]) > len(words[i+1]):
                return ""
            
            for j in range(min_length):
                if words[i][j] != words[i+1][j]:
                    adj_list[words[i][j]].add(words[i+1][j])
                    break
        
        visited = set()
        cycle = set()
        lex_order = []

        def dfs(source):
            if source in cycle:
                return False

            if source in visited:
                return True
            
            visited.add(source)
            cycle.add(source)

            neighbours = adj_list[source]
            for node in neighbours:
                if not dfs(node):
                    return False
            cycle.remove(source)
            lex_order.append(source)
            return True
        
        # if graph is disconnected, question states multiple answer scenario
        for word in words:
            for ch in word:
                if not dfs(ch):
                    return ""
        
        return ("".join(lex_order))[::-1]

# Call the test function
if __name__ == "__main__":
    s = Solution()
    print(s.foreignDictionary(["z","o"]))
    print(s.foreignDictionary(["hrn","hrf","er","enn","rfnn"]))
            
                    
                
                        
