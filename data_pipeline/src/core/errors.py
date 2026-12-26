class ModelInfrastructureError(RuntimeError):
    """A required stage model endpoint failed for technical reasons."""


class ModelConfigurationError(ModelInfrastructureError):
    """An endpoint rejected credentials or has no configured model/channel."""


__all__ = ["ModelInfrastructureError", "ModelConfigurationError"]
