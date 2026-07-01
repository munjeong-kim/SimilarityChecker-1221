from typing import Any


class SimilarityChecker:
    def __init__(self):
        self._answer = ''

        self._input_dedup = set()
        self._total_dedup = set()
        self._answer_dedup = set()

    @property
    def answer(self):
        return self._answer

    @answer.setter
    def answer(self, answer: str):
        self._answer = answer

    def check_alpha(self, input):
        if input == self._answer:
            return 40

        self.init_dedup(input)

        same_cnt = self.count_same_alpha()

        return (same_cnt / len(self._total_dedup)) * 40

    def count_same_alpha(self) -> int:
        same_cnt = 0
        for char in self._input_dedup:
            if char in self._answer_dedup:
                same_cnt += 1
        return same_cnt

    def init_dedup(self, input):
        self._input_dedup.clear()
        self._total_dedup.clear()
        self._answer_dedup.clear()

        for char in self._answer:
            self._answer_dedup.add(char)
            self._total_dedup.add(char)

        for char in input:
            self._input_dedup.add(char)
            self._total_dedup.add(char)

