# HW 16 - OOP: Football Team Management System

class FootballTeam:
    def __init__(self, team_name: str, coach: str):
        self.team_name = team_name
        self.coach = coach
        self.players = []

    def add_player(self, name: str, position: str, number: int, age: int, nationality: str) -> None:
        player = {
            "name": name,
            "position": position,
            "number": number,
            "age": age,
            "nationality": nationality,
        }
        self.players.append(player)
        print(f"{name} added to {self.team_name}")

    def find_player(self, number: int) -> dict | None:
        for player in self.players:
            if player["number"] == number:
                return player
        return None

    def remove_player(self, number: int) -> None:
        player = self.find_player(number)

        if player is None:
            print(f"No player with number {number}")
        else:
            self.players.remove(player)
            print(f"{player['name']} removed from {self.team_name}")

    def update_player(self, number: int, key: str, value) -> None:
        player = self.find_player(number)

        if player is None:
            print(f"No player with number {number}")
        else:
            player[key] = value
            print(f"Player {number} updated: {key} = {value}")

    def show_team_info(self) -> None:
        print(f"Team: {self.team_name}")
        print(f"Coach: {self.coach}")
        print("Players:")
        for player in self.players:
            print(f"  #{player['number']} {player['name']} ({player['position']})")

    def show_player_info(self, number: int) -> None:
        player = self.find_player(number)

        if player is None:
            print(f"No player with number {number}")
        else:
            for key, value in player.items():
                print(f"{key}: {value}")


team = FootballTeam("Dinamo Tbilisi", "Andres Carrasco")

team.add_player("Giorgi Mamardashvili", "Goalkeeper", 1, 26, "Georgia")
team.add_player("Khvicha Kvaratskhelia", "Forward", 7, 25, "Georgia")
team.add_player("Budu Zivzivadze", "Forward", 9, 31, "Georgia")

print()
team.show_team_info()

print()
team.update_player(7, "goal", 1)
team.show_player_info(7)

print()
team.remove_player(9)
team.remove_player(99)

print()
team.show_team_info()
