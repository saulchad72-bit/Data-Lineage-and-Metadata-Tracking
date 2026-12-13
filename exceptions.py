class ProjectError(Exception):
    """Base exception for expected project failures."""
class DataContractError(ProjectError):
    """Raised when an input record violates its data contract."""
class ReconciliationError(ProjectError):
    """Raised when source and target records do not reconcile."""
