import pytest

from SimilarityChecker import SimilarityChecker

@pytest.fixture
def checker():
    return SimilarityChecker()

def test_alpha_40(checker):
    checker.answer = 'ABC'
    assert checker.check_alpha('ABC') == 40

def test_alpha_partion(checker):
    checker.answer = 'ABC'
    assert checker.check_alpha('AAACCC') == (2/3)*40

def test_alpha_0(checker):
    checker.answer = 'ABC'
    assert checker.check_alpha('D') == 0