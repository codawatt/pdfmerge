from __future__ import annotations


class DomainError(Exception):
    """Base class for domain-level errors."""


class InvalidInputDirectory(DomainError):
    pass


class InvalidOutputPath(DomainError):
    pass


class NoPdfFilesFound(DomainError):
    pass
