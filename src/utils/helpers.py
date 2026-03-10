from typing import Any


def normalize(data: Any) -> Any:
    if isinstance(data, dict):
        return {k: normalize(v) for k, v in data.items()}
    elif isinstance(data, (list, tuple)):
        return [normalize(item) for item in data]
    elif isinstance(data, str):
        return data.strip()
    else:
        return data
