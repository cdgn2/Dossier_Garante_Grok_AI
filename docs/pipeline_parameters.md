# Pipeline Parameters

The pipeline accepts the following parameters. Each parameter is validated for
its type, value range, and compatibility with other parameters.

- **learning_rate** (`float`): Must be between `0.0` and `1.0` inclusive.
- **batch_size** (`int`): Must be between `1` and `512` inclusive.
- **optimizer** (`str`): Allowed values are `"sgd"` and `"adam"`.
- **momentum** (`float`): Must be between `0.0` and `1.0`. This parameter is
  only valid when `optimizer` is set to `"sgd"`.

Parameters not listed above will cause validation to fail.
