"""Release automation tool that manages version bumping, changelog generation, GitHub releases, and package publishing"""

from .core import ReleaseBot

__all__ = ["ReleaseBot"]
__version__ = "1.0.0"
