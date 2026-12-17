# https://school.programmers.co.kr/learn/courses/30/lessons/468371

from collections import Counter

def solution(signals):
    maxTime = 1;
    
    for i in range(len(signals)):
        time = sum(signals[i])
        maxTime = maxTime * time
    
    yellowLightTime = []
    
    for i in range(len(signals)):
        start = signals[i][0] + 1
        end = signals[i][0] + signals[i][1]
        roundTime = signals[i][0] + signals[i][1] + signals[i][2]
        total = roundTime
        yellowLightTime += range(start, end + 1)

        while total <= maxTime:
            start += signals[i][0] + signals[i][1] + signals[i][2]
            end += signals[i][0] + signals[i][1] + signals[i][2]
            yellowLightTime += range(start, end + 1)
            total += roundTime
    
    # print(yellowLightTime)
    
    lowToHigh = sorted(yellowLightTime)
    counts = Counter(lowToHigh)
    duplicates = [num for num, cnt in counts.items() if cnt == len(signals)]
    
    if len(duplicates) == 0:
        return -1
    
    return duplicates[0]
