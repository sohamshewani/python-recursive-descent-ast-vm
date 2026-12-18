from .systems import System
from .ast import Program, Expression, Number, Addition, Subtraction, Multiplication, Division, LessThan, GreaterThan, Equal, NotEqual, And, Or, Not, Variable, FunctionCall, Assignment, Block, If, While, Return
from .codegen import generate_bytecode
from typing import List, Union, Optional, Any

from . import __main__ as main

if __name__ == '__main__':
    system = System()
    program = Program([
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
    main.run(system, program)