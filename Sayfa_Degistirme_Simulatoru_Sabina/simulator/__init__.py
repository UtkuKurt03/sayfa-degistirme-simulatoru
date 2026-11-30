"""Sayfa Değiştirme Algoritmaları Simülatörü - BİM 361 İşletim Sistemleri."""
from .core import (  # noqa: F401
    PageReplacementAlgorithm, SimulationError, SimulationResult, Step,
    available_algorithms, create, run_all, validate_input,
)
# Import order = default display order (registration happens on import).
from FIFO import fifo  # noqa: F401,E402
from LRU import lru  # noqa: F401,E402
from Optimal import optimal  # noqa: F401,E402
from Clock import clock  # noqa: F401,E402
from LFU import lfu  # noqa: F401,E402
from Aging import aging  # noqa: F401,E402

__version__ = "1.0.0"
