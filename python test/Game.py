#4
class NumberGame:
    def __init__(self):
        self.target_number = 0
        self.attempts = 0

    def start_game(self, min_num=1, max_num=100):
        self.target_number =(min_num, max_num)
        self.attempts = 0

    def guess(self, number):

        if number == self.target_number:
            return "Correct!"
        elif number > self.target_number:
            return "Too high"
        else:
            return "Too low"

    def get_attempts(self):
        return self.attempts

game=NumberGame()
game.start_game(1,50)
print(game.guess(25))
print(game.guess(40))
print(f"Attempts:{game.get_attempts()}")
