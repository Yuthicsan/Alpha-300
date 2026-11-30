class Solution(object):
    def compareVersion(self, version1, version2):
        revisions_1 = version1.split(".")
        revisions_2 = version2.split(".")
        res = 0
        for i in range(max(len(revisions_1), len(revisions_2))):
            current_revision_1 = int(revisions_1[i]) if i < len(revisions_1) else 0
            current_revision_2 = int(revisions_2[i]) if i < len(revisions_2) else 0

            if current_revision_1 > current_revision_2: 
                return 1
            elif current_revision_1 < current_revision_2: 
                return -1
        return res 