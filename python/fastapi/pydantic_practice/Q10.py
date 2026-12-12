# Q10. SecretStr, HttpUrl, ByteSize, & Json[T] (Medium — 9 Points — Step 4)
# Create AIProviderConfig(BaseModel) with:
from pydantic import BaseModel, ValidationError, HttpUrl, SecretStr, ByteSize, Json
# import json
class AIProviderConfig(BaseModel):
    endpoint: HttpUrl
    api_key: SecretStr
    max_memory: ByteSize
    model_params: Json[dict[str,float]]


# endpoint: HttpUrl
# api_key: SecretStr
# max_memory: ByteSize
# model_params: Json[dict[str, float]]
# Tasks:
try:
    obj1 = AIProviderConfig(
        endpoint="https://api.example.com/v1/generate",
        api_key="sk-prod-very-secret-9876",
        max_memory="8GB",
        model_params='{"temperature": 0.2, "top_p": 0.95}'

    )
    # obj2 = AIProviderConfig(
    #     endpoint="not a valid url",
    #     api_key="sk-prod-very-secret-9876",
    #     max_memory="8GB",
    #     model_params='{bad json}'

    # )
    print(obj1)
    print(obj1.api_key.get_secret_value())
    print(str(obj1.endpoint))
    print(obj1.max_memory)
    print(obj1.max_memory.human_readable())
    print(type(obj1.model_params))
except ValidationError as e:
    print(e.error_count())
    for err in e.errors():
        print(f"{err['loc']}, {err['type']}, {err['msg']}")
# Instantiate AIProviderConfig with:
# endpoint="https://api.example.com/v1/generate"
# api_key="sk-prod-very-secret-9876"
# max_memory="8GB"
# model_params='{"temperature": 0.2, "top_p": 0.95}'
# Print the config object and confirm api_key is masked (**********).
# Print cfg.api_key.get_secret_value(), str(cfg.endpoint), cfg.max_memory.human_readable(), and type(cfg.model_params) (dict).
# Inside try / except ValidationError, verify invalid endpoint="not-a-url" and invalid JSON string model_params="{bad json}" are rejected.
