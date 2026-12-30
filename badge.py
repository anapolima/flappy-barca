from resource_path import asset_path


class Badge:
    def __init__(self, team, assets):
        self.path = self._get_badge(team)
        self.image, self.mask = assets.get_badge(team)

    def _get_badge(self, team):
        return asset_path("opponents", team, "badge.png")
