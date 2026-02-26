from abc import ABC, abstractmethod

class Game(ABC):
    def __init__(self, title, description):
        self.title = title
        self.description = description

    def title(self):
        print(f"You are playing {self.title}")

    def description(self):
        print(f"{self.description}")

    @abstractmethod
    def play_game(self):
        pass

    @abstractmethod
    def handle_options(self):
        pass

class OnlineGame(Game):
    def linktoleaderboard(self):
        print("Showing leaderboard: \n")

    def sendchatmessage(self):
        message = input("Message -> ").strip()
        print(f"Sending {message}")

    def play_game(self):
        print("Connecting to servers..")

    def handle_options(self):
        self.linktoleaderboard()
        self.sendchatmessage()

class LocalGame(Game):
    def highScore(self):
        print("Your high score is 5 points!")

    def save_game(self):
        print("Saving Game..")

    def play_game(self):
        print("Starting local game..")

    def handle_options(self):
        self.highScore()
        save = input("Do you want to save game (y/n)?: ").lower().strip()
        if save == "y":
            self.save_game()
        else:
            print("Resuming game..")

local_game = LocalGame("Csgo 2", "Fps shooter")
online_game = OnlineGame("Valorant", "Fps shooter")

print(f"Game options: {online_game.title}, {local_game.title}")
local_game.description
print("Welcome!\nWould you like to play (local or online game): ")
user_choice = input("Choice -> ")

if user_choice == "local":
    local_game.handle_options()
elif user_choice == "online":
    online_game.handle_options()
else:
    print("Invalid choice.")