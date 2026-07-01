import pytest

from SimilarityChecker import SimilarityChecker

@pytest.fixture
def checker():
    return SimilarityChecker()

def test_alpha(checker):
    checker.answer = 'ABC'
    assert checker.check_alpha('ABC') == 40


