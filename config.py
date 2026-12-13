from dataclasses import dataclass

@dataclass(frozen=True)
class Settings:
    project_name: str
    environment: str = "dev"
    batch_size: int = 500
    log_level: str = "INFO"

    @classmethod
    def from_mapping(cls, values):
        batch_size = int(values.get("batch_size", 500))
        if batch_size < 1:
            raise ValueError("batch_size must be positive")
        environment = values.get("environment", "dev")
        if environment not in {"dev", "test", "stage", "prod"}:
            raise ValueError("unsupported environment")
        return cls(project_name=values["project_name"], environment=environment,
                   batch_size=batch_size, log_level=values.get("log_level", "INFO").upper())
