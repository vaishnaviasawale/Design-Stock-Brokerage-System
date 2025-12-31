from abc import ABC, abstractmethod
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from stock import Stock

# TYPE_CHECKING is always False at runtime. It is treated as True by 
# static type checkers

# Direct stock import at runtime can cause problems like:
# Circular imports
# Unnecessary runtime dependencies
# Slower imports

class StockObserver(ABC):

    @abstractmethod
    def update(self, stock: 'Stock') -> None:
        pass

# stock: Stock is a forward reference
# At runtime, Python evaluates type annotations unless:
# They are strings, or
# You use from __future__ import annotations
# If Stock isn’t defined yet (or causes circular imports), a string prevents
# Python from trying to resolve it immediately.

# stock: Stock does not enforce anything at runtime
# Python type hints are:
# Not enforced
# Only metadata
# Used by static analysis tools, IDEs, linters

# This code will run just fine:
# observer.update("not a stock")
# No exception will be raised unless you add explicit runtime checks.

# TYPE_CHECKING is False at runtime
# Therefore this block is skipped
# Result: stock is NOT imported at runtime
# So this file does not load stock.py when the program runs.
# stock is imported only when Python executes a real import statement, such as:
# outside a TYPE_CHECKING guard.