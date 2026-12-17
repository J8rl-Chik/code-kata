# https://school.programmers.co.kr/learn/courses/30/lessons/468370

def parseSpoiler(string):
    return [' ' if s == ' ' else '*' for s in string]

def solution(msg, spoiler_ranges):
    words = [];
    spoiler_msg = list(msg);
    # print(spoiler_msg)
    
    for spoiler_range in spoiler_ranges:
        start, end = spoiler_range
        # print(start, end, len(msg))
        
        startBlank = msg.rfind(' ', 0, start + 1);
        endBlank = msg.find(' ', end, len(msg));
                
        if startBlank == -1:
            startBlank = 0
        
        if endBlank == -1:
            endBlank = len(msg) - 1;
        
        words += msg[startBlank:endBlank + 1].split();
        spoiler_msg[start:end + 1] = parseSpoiler(spoiler_msg[start:end + 1])
        # print(spoiler_msg);
        # print(msg[startBlank:endBlank])
        # print(startBlank)
        # print(endBlank)
    # print(''.join(spoiler_msg))
    spoiler_msg = ''.join(spoiler_msg).split()
    # spoiler_msg = ([parseSpoiler(f) for f in spoiler_msg])
    print(spoiler_msg)
    
    usedWords = []
    # words = list(dict.fromkeys(words));
    print(words)
    count = 0 
    
    for word in words:
        if word in usedWords or word in spoiler_msg:
            continue
        print(word)
        count += 1
        usedWords.append(word)
        # print(usedWords)
    return count
