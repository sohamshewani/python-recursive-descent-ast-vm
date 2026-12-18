from .systems import System
from .ast import Program, Expression, Number, Addition, Subtraction, Multiplication, Division, LessThan, GreaterThan, Equal, NotEqual, And, Or, Not, Variable, FunctionCall, Assignment, Block, If, While, Return
from .codegen import generate_bytecode
from typing import List, Union, Optional, Any

import pytest

@pytest.fixture
def system():
    return System()

@pytest.fixture
def program():
    return Program([
        Number(1),
        Number(2),
        Addition(),
        Subtraction(),
        Multiplication(),
        Division(),
        LessThan(),
        GreaterThan(),
        Equal(),
        NotEqual(),
        And(),
        Or(),
        Not(),
        Variable('x'),
        FunctionCall('f', [], Block([Number(1)])),
        Assignment('x', Number(2)),
        If(Number(0), Block([Number(3)]), Block([Number(4)])),
        While(Number(0), Block([Number(5)])),
        Return(Number(6))
    ])


def test_system(system, program):
    bytecode = generate_bytecode(program)
    system.execute(bytecode)
    assert system.stack == [6]