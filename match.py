import random

from opponent import Opponent
from players import players


class Match:
    AVAILABLE_OPPONENTS = [
        "realmadrid",
        "valencia",
        "atleticodemadrid",
        "athleticbilbao",
        "realbetis"
    ]

    AVAILABLE_PLAYERS = list(vars(players))

    def __init__(self, assets):
        opponent_name = random.choice(self.AVAILABLE_OPPONENTS)
        player_name = random.choice(self.AVAILABLE_PLAYERS)

        self.opponent = Opponent(opponent_name, assets)
        self.player_name = player_name
        self.player_data = getattr(players, player_name)

        self.is_home = random.choice([True, False])

        if self.is_home:
            self.stadium = assets.get_stadium("barcelona")
        else:
            self.stadium = self.opponent.stadium
