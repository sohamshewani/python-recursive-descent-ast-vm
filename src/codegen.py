from .ast import Program, Expression, Number, Addition, Subtraction, Multiplication, Division, LessThan, GreaterThan, Equal, NotEqual, And, Or, Not, Variable, FunctionCall, Assignment, Block, If, While, Return
from typing import List, Union, Optional, Any


class Bytecode:
    def __init__(self, instructions: List[str]):
        self.instructions = instructions

    def __repr__(self):
        return f'Bytecode({self.instructions!r})'


def generate_bytecode(ast: Program) -> Bytecode:
    instructions = []
    for statement in ast.statements:
        if isinstance(statement, Number):
            instructions.append(f'PUSH {statement.value!r}
')
        elif isinstance(statement, Addition):
            instructions.append(f'ADD
')
        elif isinstance(statement, Subtraction):
            instructions.append(f'SUB
')
        elif isinstance(statement, Multiplication):
            instructions.append(f'MUL
')
        elif isinstance(statement, Division):
            instructions.append(f'DIV
')
        elif isinstance(statement, LessThan):
            instructions.append(f'LT
')
        elif isinstance(statement, GreaterThan):
            instructions.append(f'GT
')
        elif isinstance(statement, Equal):
            instructions.append(f'EQ
')
        elif isinstance(statement, NotEqual):
            instructions.append(f'NEQ
')
        elif isinstance(statement, And):
            instructions.append(f'AND
')
        elif isinstance(statement, Or):
            instructions.append(f'OR
')
        elif isinstance(statement, Not):
            instructions.append(f'NOT
')
        elif isinstance(statement, Variable):
            instructions.append(f'LOAD {statement.name!r}
')
        elif isinstance(statement, FunctionCall):
            instructions.append(f'CALL {statement.name!r}
')
        elif isinstance(statement, Assignment):
            instructions.append(f'SET {statement.name!r}
')
        elif isinstance(statement, Block):
            instructions.extend(generate_bytecode(statement))
        elif isinstance(statement, If):
            instructions.append(f'IF {statement.condition!r}
')
        elif isinstance(statement, While):
            instructions.append(f'WHILE {statement.condition!r}
')
        elif isinstance(statement, Return):
            instructions.append(f'RETURN {statement.value!r}
')
    return Bytecode(instructions)