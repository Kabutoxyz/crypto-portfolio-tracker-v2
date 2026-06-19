"""Portfolio management and P&L tracking."""
from dataclasses import dataclass, field
from datetime import datetime
from typing import Dict, Optional


@dataclass
class Position:
    """A single asset position."""
    symbol: str
    quantity: float
    avg_cost: float  # USD per unit
    current_price: float = 0.0

    @property
    def value(self) -> float:
        return self.quantity * self.current_price

    @property
    def cost_basis(self) -> float:
        return self.quantity * self.avg_cost

    @property
    def pnl(self) -> float:
        return self.value - self.cost_basis

    @property
    def pnl_pct(self) -> float:
        if self.cost_basis == 0:
            return 0.0
        return (self.pnl / self.cost_basis) * 100


class Portfolio:
    """Manage a crypto portfolio across positions."""

    def __init__(self, name: str = "default"):
        self.name = name
        self.positions: Dict[str, Position] = {}
        self.history: list = []

    def add_position(self, symbol: str, quantity: float, price: float) -> None:
        """Add or update a position."""
        symbol = symbol.upper()
        if symbol in self.positions:
            pos = self.positions[symbol]
            total_cost = pos.cost_basis + (quantity * price)
            pos.quantity += quantity
            pos.avg_cost = total_cost / pos.quantity if pos.quantity else 0
        else:
            self.positions[symbol] = Position(
                symbol=symbol, quantity=quantity,
                avg_cost=price, current_price=price,
            )

    def update_prices(self, prices: Dict[str, float]) -> None:
        """Update current prices for all positions."""
        for symbol, pos in self.positions.items():
            if symbol in prices:
                pos.current_price = prices[symbol]

    @property
    def total_value(self) -> float:
        return sum(p.value for p in self.positions.values())

    @property
    def total_pnl(self) -> float:
        return sum(p.pnl for p in self.positions.values())

    def allocation(self) -> Dict[str, float]:
        """Get percentage allocation per asset."""
        total = self.total_value
        if total == 0:
            return {}
        return {
            s: round((p.value / total) * 100, 2)
            for s, p in self.positions.items()
        }
