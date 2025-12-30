import torch
from pydantic_tensor import Tensor
from typing import Any, Literal, TypeAlias

IntTensor: TypeAlias = Tensor[torch.Tensor, Any, Literal["int64"]]
BFloatTensor: TypeAlias = Tensor[torch.Tensor, Any, Literal["bfloat16"]]