"""Validation utilities for pipeline parameters.

This module validates parameter dictionaries against a predefined schema
checking for type, range, and compatibility issues.
"""
from typing import Any, Dict


class ValidationError(Exception):
    """Raised when parameter validation fails."""


SCHEMA: Dict[str, Dict[str, Any]] = {
    "learning_rate": {"type": float, "min": 0.0, "max": 1.0},
    "batch_size": {"type": int, "min": 1, "max": 512},
    "optimizer": {"type": str, "choices": ["sgd", "adam"]},
    # momentum only applicable when optimizer is sgd
    "momentum": {
        "type": float,
        "min": 0.0,
        "max": 1.0,
        "requires": {"optimizer": "sgd"},
    },
}


def validate_parameters(params: Dict[str, Any]) -> None:
    """Validate a dictionary of parameters.

    Parameters
    ----------
    params: Dict[str, Any]
        Mapping of parameter names to their values.

    Raises
    ------
    TypeError
        If a parameter has an invalid type.
    ValueError
        If a parameter value is out of range, incompatible, or unknown.
    """
    for name, spec in SCHEMA.items():
        if name not in params:
            continue
        value = params[name]
        expected = spec.get("type")
        if expected and not isinstance(value, expected):
            raise TypeError(f"{name} must be of type {expected.__name__}")

        if isinstance(value, (int, float)):
            min_v = spec.get("min")
            max_v = spec.get("max")
            if min_v is not None and value < min_v:
                raise ValueError(f"{name} must be >= {min_v}")
            if max_v is not None and value > max_v:
                raise ValueError(f"{name} must be <= {max_v}")

        choices = spec.get("choices")
        if choices and value not in choices:
            raise ValueError(f"{name} must be one of {choices}")

        requires = spec.get("requires")
        if requires:
            for req_name, req_val in requires.items():
                if params.get(req_name) != req_val:
                    raise ValueError(
                        f"{name} requires {req_name}={req_val}, got {params.get(req_name)!r}"
                    )

    for name in params:
        if name not in SCHEMA:
            raise ValueError(f"Unknown parameter: {name}")
