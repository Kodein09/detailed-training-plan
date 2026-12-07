def robot_travel(s: str) -> int:
    puzzle = "roygbv" * (len(s) + 1)
    num = 0
    i,j = 0, 0

    while i < len(s):
        j += 1
        num += 1
        if puzzle[j] == s[i]:
            i += 1
    return num

puzzle: str = "bbvrgrbgogrbvrbgbrrbgogbvgbvrgvgbvrgovboggrovvvgvrgvrvogrrrbvgrbrggbbvbrgbgvvrrogvvobvgggrbogvvvbororobvgggbgbgrogvrgvvggbbvvbrggbgvgvggbovgbrrvrgrgggrgbrgbgbgobvbvvbbbbgbvgvrrrgrgrgrbggobbgbgvbvgrbgbrbvrovvvvbroobgvbbogovgroogbvgrvrgggvrroobgvbbgvorgvgogbobgobvvgoggrbrgbrgbgbbgogbvgrobbbvgvvgvrgbrbgbgvggrrbrovgggbrbvrgborrggvbbvbgbvrgvbvrbgggbrovgbobbvgrvbboggrrrbbrborovogvrrbororgvbrbobgovbbbvrbogvbogvgvbrorbbrbbggrogggbrgobbrggoogrogvrbvvrgvgvgggbvovobrvggvggbrbggrvboorbborbbggbrgggvgvgbogbbrogvbrggvrogrvvgvgbbvovgrgbgbgvvgvrvrbbrggbgvbbvbbbrbvborrbvvrgbrorbvvrvggboogbrvorbbovbgrrggbrvogvgvggbvbvgorggggrvrvvogbvorgvgbgggvggrgovbvgrvboovgovbbgorgovgbgoboggrvvvbgbvvvvvbbogvrbrvogrbrgvggrrrgbvgbbgrgbbggbrbgvrbgorbvbvgvgbbobrbbbobgvvvogvvvrbrgvvbgbbgogrgrgggvrrogbrbrrrbrrgbvrvbvrvovbvgbbbbgggggvbgbvgrgbbvbvgrgvrovvgvrggvvgvboborbrbobgbrbggbvrvgogbbgggvbvbvbbbrggbggvbrvbgrrbvgvgbgoogbgrrgrgrvrrvgrbbbggvvbbobobvvoobrrvvvvbrbbogrvoobogbgorvbgrbgbvbgvvvobrbbgvgborrobrrgbbrogvorggborbrgvogvrobv"
print(robot_travel(puzzle))


def rearraging(s: str) -> int:
    track = "roygbv"
    pos = 0
    total = 0

    #count all character
    count_program = {}
    for char in s:
        if char not in count_program:
            count_program[char] = 1
        else:
            count_program[char] += 1

    for _ in range(len(s)):
        for dist in range(6, 0, -1):
            next_pos = (pos + dist) % len(track)
            color = track[next_pos]
            if count_program.get(color, 0) > 0:
                count_program[color] -= 1
                total += dist
                pos = next_pos
                break

    return total

print(rearraging(puzzle))