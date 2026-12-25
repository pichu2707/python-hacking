def losing_team_captain(teams: list = [["Paul", "Jonh", "Ringo", "George"]]):
    """Give a list of temas of teams, where each team is a list of names, return the 2nd player (captain)
    from the last listed team"""
    return teams[-1][1]


print(losing_team_captain())
