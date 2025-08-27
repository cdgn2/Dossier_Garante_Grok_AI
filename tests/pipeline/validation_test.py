import pytest

from pipeline.validation import validate_parameters, ValidationError


def test_valid_parameters():
    params = {
        "learning_rate": 0.1,
        "batch_size": 32,
        "optimizer": "sgd",
        "momentum": 0.9,
    }
    validate_parameters(params)


def test_type_check():
    params = {"batch_size": "32"}
    with pytest.raises(TypeError):
        validate_parameters(params)


def test_range_check():
    params = {"batch_size": 0}
    with pytest.raises(ValueError):
        validate_parameters(params)


def test_choice_check():
    params = {"optimizer": "rmsprop"}
    with pytest.raises(ValueError):
        validate_parameters(params)


def test_compatibility_check():
    params = {"optimizer": "adam", "momentum": 0.9}
    with pytest.raises(ValueError):
        validate_parameters(params)


