"""Gate-level combinational netlist and zero-delay logic simulation.

A netlist is a directed acyclic graph (DAG): each gate reads some nets and drives
exactly one net. Primary inputs are nets with no driver gate.
"""

from __future__ import annotations

from collections import deque
from dataclasses import dataclass
from enum import Enum


class GateType(Enum):
    BUF = "buf"
    NOT = "not"
    AND = "and"
    OR = "or"
    NAND = "nand"
    NOR = "nor"
    XOR = "xor"
    XNOR = "xnor"


def _eval(kind: GateType, ins: list[int]) -> int:
    if kind is GateType.BUF:
        return ins[0]
    if kind is GateType.NOT:
        return 1 - ins[0]
    if kind in (GateType.AND, GateType.NAND):
        v = int(all(ins))
    elif kind in (GateType.OR, GateType.NOR):
        v = int(any(ins))
    else:  # XOR / XNOR
        v = sum(ins) & 1
    return 1 - v if kind in (GateType.NAND, GateType.NOR, GateType.XNOR) else v


@dataclass(frozen=True)
class Gate:
    name: str
    kind: GateType
    inputs: tuple[str, ...]
    output: str


class CombinationalLoopError(ValueError):
    """Raised when the netlist contains a cycle (combinational loop)."""


class Netlist:
    def __init__(self, name: str = "top") -> None:
        self.name = name
        self.inputs: list[str] = []
        self.outputs: list[str] = []
        self.gates: dict[str, Gate] = {}
        self._driver: dict[str, str] = {}  # net -> gate name

    def add_input(self, net: str) -> None:
        if net in self._driver or net in self.inputs:
            raise ValueError(f"net {net!r} already driven")
        self.inputs.append(net)

    def add_output(self, net: str) -> None:
        self.outputs.append(net)

    def add_gate(self, name: str, kind: GateType, inputs: list[str], output: str) -> Gate:
        if name in self.gates:
            raise ValueError(f"duplicate gate {name!r}")
        if output in self._driver or output in self.inputs:
            raise ValueError(f"net {output!r} has multiple drivers")
        arity = len(inputs)
        if kind in (GateType.BUF, GateType.NOT) and arity != 1:
            raise ValueError(f"{kind.value} needs exactly 1 input")
        if arity == 0:
            raise ValueError("gate needs at least one input")
        g = Gate(name, kind, tuple(inputs), output)
        self.gates[name] = g
        self._driver[output] = name
        return g

    def driver(self, net: str) -> Gate | None:
        name = self._driver.get(net)
        return self.gates[name] if name else None

    def topological_order(self) -> list[Gate]:
        """Kahn's algorithm, O(V + E). Raises on combinational loops or undriven nets."""
        known = set(self.inputs) | set(self._driver)
        fanout: dict[str, list[str]] = {}
        indeg: dict[str, int] = {}
        for g in self.gates.values():
            deps = 0
            for net in g.inputs:
                if net not in known:
                    raise ValueError(f"net {net!r} (input of {g.name}) is undriven")
                if net in self._driver:
                    fanout.setdefault(self._driver[net], []).append(g.name)
                    deps += 1
            indeg[g.name] = deps
        queue = deque(n for n, d in indeg.items() if d == 0)
        order: list[Gate] = []
        while queue:
            n = queue.popleft()
            order.append(self.gates[n])
            for m in fanout.get(n, []):
                indeg[m] -= 1
                if indeg[m] == 0:
                    queue.append(m)
        if len(order) != len(self.gates):
            raise CombinationalLoopError("netlist contains a combinational loop")
        return order

    def simulate(self, vector: dict[str, int]) -> dict[str, int]:
        """Zero-delay simulation. Returns values of the primary outputs."""
        values = {net: int(vector[net]) & 1 for net in self.inputs}
        for g in self.topological_order():
            values[g.output] = _eval(g.kind, [values[i] for i in g.inputs])
        return {o: values[o] for o in self.outputs}
