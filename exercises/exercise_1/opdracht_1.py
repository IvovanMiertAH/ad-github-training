def likes(team: list) -> str:
    if len(team) == 0:
        output = 'No names given as input. Try again'
    if len(team) == 1:
        first_name = team[0]
        output = f"{first_name} likes this"
    if len(team) == 2:
        first_name = team[0]
        second_name = team[1]
        output = f"{first_name} en {second_name} like this"
    if len(team) > 2:
        output = 'Too many names as input. A maximum of two names will be accepted'
    return output


output = likes(["Niels"])
print(output)