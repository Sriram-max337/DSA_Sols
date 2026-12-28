class Solution:
    def minLights(self, lights: list[int]) -> int:
        n = len(lights)
        ranges = []

        for i in range(n):
            if lights[i] > 0:
                ranges.append((max(0,i-lights[i]), min(n-1, i+lights[i])))

        if not ranges:
            return ceil(n/3)

        sorted_ranges = sorted(ranges, key=lambda x: (x[0], x[1]))
        curr_start = sorted_ranges[0][0]
        curr_end = sorted_ranges[0][1]

        merged = []
        for r in sorted_ranges:
            if r[0] <= curr_end + 1:
                curr_end = max(curr_end, r[1])
            else:
                merged.append((curr_start, curr_end))
                curr_start, curr_end = r[0], r[1]

        merged.append((curr_start, curr_end))

        gaps = []

        if merged[0][0] > 0:
            gaps.append(merged[0][0])

        for m in range(1,len(merged)):
            if merged[m][0] - merged[m-1][1] > 0:
                gaps.append(merged[m][0] - merged[m-1][1]-1)

        if (n-1) - merged[-1][1] > 0:
            gaps.append((n-1) - merged[-1][1])


        return sum(ceil(g / 3) for g in gaps)