class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        dist_lst = []
        c = Counter(arr)

        for key, val in c.items():
            if val == 1:
                dist_lst.append(key)

        if len(dist_lst)-1 < k-1:
            return ""
        else:
            return dist_lst[k-1]