import itertools

import pytest

from tinyeda.netlist import CombinationalLoopError, GateType, Netlist


def full_adder() -> Netlist:
    n = Netlist("fa")
    for x in ("a", "b", "cin"):
        n.add_input(x)
    n.add_gate("x1", GateType.XOR, ["a", "b"], "p")
    n.add_gate("x2", GateType.XOR, ["p", "cin"], "sum")
    n.add_gate("a1", GateType.AND, ["a", "b"], "g")
    n.add_gate("a2", GateType.AND, ["p", "cin"], "t")
    n.add_gate("o1", GateType.OR, ["g", "t"], "cout")
    n.add_output("sum")
    n.add_output("cout")
    return n


def test_full_adder_truth_table():
    n = full_adder()
    for a, b, c in itertools.product((0, 1), repeat=3):
        out = n.simulate({"a": a, "b": b, "cin": c})
        assert out["sum"] + 2 * out["cout"] == a + b + c


def test_topological_order_respects_dependencies():
    n = full_adder()
    seen = set(n.inputs)
    for g in n.topological_order():
        assert all(i in seen for i in g.inputs)
        seen.add(g.output)


@pytest.mark.parametrize("kind,expected", [
    (GateType.NAND, [1, 1, 1, 0]),
    (GateType.NOR, [1, 0, 0, 0]),
    (GateType.XNOR, [1, 0, 0, 1]),
])
def test_inverting_gates(kind, expected):
    n = Netlist()
    n.add_input("a")
    n.add_input("b")
    n.add_gate("g", kind, ["a", "b"], "y")
    n.add_output("y")
    got = [n.simulate({"a": a, "b": b})["y"] for a, b in itertools.product((0, 1), repeat=2)]
    assert got == expected


def test_combinational_loop_detected():
    n = Netlist()
    n.add_input("a")
    n.add_gate("g1", GateType.AND, ["a", "y2"], "y1")
    n.add_gate("g2", GateType.NOT, ["y1"], "y2")
    with pytest.raises(CombinationalLoopError):
        n.topological_order()


def test_multiple_drivers_rejected():
    n = Netlist()
    n.add_input("a")
    n.add_gate("g1", GateType.NOT, ["a"], "y")
    with pytest.raises(ValueError):
        n.add_gate("g2", GateType.BUF, ["a"], "y")
