
class Board:
    def __init__(self):
        self.grid = [" " for _ in range(9)]

    def display(self):
        print()
        for i in range(0, 9, 3):
            print(" | ".join(self.grid[i:i+3]))
            if i < 6:
                print("---------")

    def make_move(self, position, symbol):
        if 0 <= position < 9 and self.grid[position] == " ":
            self.grid[position] = symbol
            return True
        return False

    def reset(self):
        self.grid = [" " for _ in range(9)]



from abc import ABC, abstractmethod


class Player(ABC):
    def __init__(self, symbol):
        self.symbol = symbol

    @abstractmethod
    def choose_move(self, board):
        pass


class HumanPlayer(Player):
    def choose_move(self, board):
        while True:
            try:
                position = int(input("Enter position (1-9): ")) - 1

                if board.make_move(position, self.symbol):
                    return

                print("Invalid position! Try again.")

            except ValueError:
                print("Please enter a number.")

import random


class Strategy(ABC):
    @abstractmethod
    def choose_move(self, board):
        pass


class RandomStrategy(Strategy):
    def choose_move(self, board):
        available = [
            i for i in range(9)
            if board.grid[i] == " "
        ]
        return random.choice(available)
    


class MediumStrategy(Strategy):
    def choose_move(self, board):
        available = [
            i for i in range(9) if board.grid[i] == " "
        ]

        for symbol in ["O", "X"]:
            for position in available:
                board.grid[position] = symbol

                if self.check_win(board, symbol):
                    board.grid[position] = " "
                    return position

                board.grid[position] = " "

        return random.choice(available)

    def check_win(self, board, symbol):
        wins = [
            (0,1,2), (3,4,5), (6,7,8),
            (0,3,6), (1,4,7), (2,5,8),
            (0,4,8), (2,4,6)
        ]

        return any(
            all(board.grid[i] == symbol for i in line)
            for line in wins
        )


class HardStrategy(Strategy):
    def choose_move(self, board):
        available = [
            i for i in range(9) if board.grid[i] == " "
        ]

        best_score = -100
        best_move = available[0]

        for move in available:
            board.grid[move] = "O"
            score = self.minimax(board, False)
            board.grid[move] = " "

            if score > best_score:
                best_score = score
                best_move = move

        return best_move

    def minimax(self, board, is_maximizing):
        wins = [
            (0,1,2), (3,4,5), (6,7,8),
            (0,3,6), (1,4,7), (2,5,8),
            (0,4,8), (2,4,6)
        ]

        if any(all(board.grid[i] == "O" for i in line) for line in wins):
            return 1

        if any(all(board.grid[i] == "X" for i in line) for line in wins):
            return -1

        if " " not in board.grid:
            return 0

        if is_maximizing:
            best = -100
            for i in range(9):
                if board.grid[i] == " ":
                    board.grid[i] = "O"
                    best = max(best, self.minimax(board, False))
                    board.grid[i] = " "
            return best

        best = 100
        for i in range(9):
            if board.grid[i] == " ":
                board.grid[i] = "X"
                best = min(best, self.minimax(board, True))
                board.grid[i] = " "
        return best



    

class ComputerPlayer(Player):
    def __init__(self, symbol, strategy):
        super().__init__(symbol)
        self.strategy = strategy

    def choose_move(self, board):
        position = self.strategy.choose_move(board)
        board.make_move(position, self.symbol)
        print("Computer played:", position + 1)


class Game:
    def __init__(self, player1, player2):
        self.board = Board()
        self.players = [player1, player2]
        self.current = 0

    def check_winner(self, symbol):
        winning_positions = [
            (0, 1, 2), (3, 4, 5), (6, 7, 8),
            (0, 3, 6), (1, 4, 7), (2, 5, 8),
            (0, 4, 8), (2, 4, 6)
        ]

        for a, b, c in winning_positions:
            if (self.board.grid[a] == symbol and
                self.board.grid[b] == symbol and
                self.board.grid[c] == symbol):
                return True

        return False

    def play(self):
        while True:
            self.board.display()
            player = self.players[self.current]

            print("Player", player.symbol, "turn")
            player.choose_move(self.board)

            if self.check_winner(player.symbol):
                self.board.display()
                print(player.symbol, "WINS!")
                break

            if " " not in self.board.grid:
                self.board.display()
                print("DRAW!")
                break

            self.current = 1 - self.current




def main():
    print("===== X-O GAME =====")
    print("1. Player vs Player")
    print("2. Player vs Computer")

    mode = input("Choose mode: ")

    if mode == "1":
        player1 = HumanPlayer("X")
        player2 = HumanPlayer("O")

    elif mode == "2":
        print("1. Easy")
        print("2. Medium")
        print("3. Hard")

        level = input("Choose difficulty: ")

        strategies = {
            "1": RandomStrategy(),
            "2": MediumStrategy(),
            "3": HardStrategy()
        }

        if level not in strategies:
            print("Invalid choice")
            return

        player1 = HumanPlayer("X")
        player2 = ComputerPlayer("O", strategies[level])

    else:
        print("Invalid choice")
        return

    game = Game(player1, player2)
    game.play()


if __name__ == "__main__":
    main()


