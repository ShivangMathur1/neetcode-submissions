class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        visited = set()
        premap = defaultdict(list)
        for course, pre in prerequisites:
            premap[course].append(pre)


        def dfs(course):
            if course in visited:
                return False
            visited.add(course)
            for i in premap[course]:
                if not dfs(i):
                    return False
            visited.remove(course)
            premap[course] = []
            return True

        for i in range(numCourses):
            if not dfs(i):
                return False
        
        return True