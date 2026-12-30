from badge import Badge
from resource_path import asset_path


class Opponent:
    def __init__(self, name, assets):
        self.name = name
        self.stadium_path = self._get_stadium(name)
        self.stadium = assets.get_stadium(name)
        self.badge = Badge(name, assets)

    def _get_stadium(self, opponent):
        return asset_path("opponents", opponent, "stadium.png")

