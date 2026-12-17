class Solution:
    def calPoints(self, operations: list[str]) -> int:
        record = []
        for i in operations:
            if i == "+":
                sumprev2 = record[-1]+record[-2]
                record.append(sumprev2)
            elif i == "D":
                doublePrevScore = record[-1]*2
                record.append(doublePrevScore)
            elif i == "C":
                record.pop()
            else:
                number = int(i)
                record.append(number)
        return sum(record)