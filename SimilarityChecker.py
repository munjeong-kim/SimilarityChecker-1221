class SimilarityChecker:
    def __init__(self):
        self._answer = ''

    @property
    def answer(self):
        return self._answer

    @answer.setter
    def answer(self, answer: str):
        self._answer = answer

    def check_alpha(self, param):
        if param == self._answer:
            return 40

        return 0

