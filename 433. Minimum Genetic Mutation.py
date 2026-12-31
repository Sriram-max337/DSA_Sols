class Solution:
    def minMutation(self, startGene: str, endGene: str, bank: list[str]) -> int:
        HS = set(bank)
        queue = deque([startGene])
        min_mutations = 0
        visited = {startGene}

        if endGene not in bank:
            return -1

        def bfs():
            nonlocal min_mutations
            while queue:
                for i in range(len(queue)):
                    mutation = queue.popleft()
                    if mutation == endGene:
                        return min_mutations

                    for j in range(len(mutation)):
                        for char in ["A","C","G","T"]:
                            if mutation[j] == char:
                                continue
                            mutat_gene = mutation[:j] + char + mutation[j+1:]
                            if mutat_gene in HS and mutat_gene not in visited:
                                visited.add(mutat_gene)
                                queue.append(mutat_gene)
                min_mutations += 1
            return -1

        return bfs()