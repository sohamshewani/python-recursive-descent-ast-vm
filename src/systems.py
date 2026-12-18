from .ast import Program, Expression, Number, Addition, Subtraction, Multiplication, Division, LessThan, GreaterThan, Equal, NotEqual, And, Or, Not, Variable, FunctionCall, Assignment, Block, If, While, Return
from .codegen import generate_bytecode
from typing import List, Union, Optional, Any


class System:
    def __init__(self):
        self.stack = []
        self.environment = {}

    def execute(self, bytecode: Bytecode):
        for instruction in bytecode.instructions:
            if instruction.startswith('PUSH '):
                value = eval(instruction[5:])
                self.stack.append(value)
            elif instruction.startswith('ADD '):
                self.stack[-2] += self.stack[-1]
                self.stack.pop()
            elif instruction.startswith('SUB '):
                self.stack[-2] -= self.stack[-1]
                self.stack.pop()
            elif instruction.startswith('MUL '):
                self.stack[-2] *= self.stack[-1]
                self.stack.pop()
            elif instruction.startswith('DIV '):
                self.stack[-2] /= self.stack[-1]
                self.stack.pop()
            elif instruction.startswith('LT '):
                self.stack[-2] = self.stack[-2] < self.stack[-1]
                self.stack.pop()
            elif instruction.startswith('GT '):
                self.stack[-2] = self.stack[-2] > self.stack[-1]
                self.stack.pop()
            elif instruction.startswith('EQ '):
                self.stack[-2] = self.stack[-2] == self.stack[-1]
                self.stack.pop()
            elif instruction.startswith('NEQ '):
                self.stack[-2] = self.stack[-2] != self.stack[-1]
                self.stack.pop()
            elif instruction.startswith('AND '):
                self.stack[-2] = self.stack[-2] and self.stack[-1]
                self.stack.pop()
            elif instruction.startswith('OR '):
                self.stack[-2] = self.stack[-2] or self.stack[-1]
                self.stack.pop()
            elif instruction.startswith('NOT '):
                self.stack[-1] = not self.stack[-1]
            elif instruction.startswith('LOAD '):
                name = instruction[5:]
                value = self.environment[name]
                self.stack.append(value)
            elif instruction.startswith('CALL '):
                name = instruction[5:]
                function = self.environment[name]
                arguments = [self.stack.pop() for _ in function.arguments]
                result = function(*arguments)
                self.stack.append(result)
            elif instruction.startswith('SET '):
                name = instruction[4:]
                self.environment[name] = self.stack.pop()
            elif instruction.startswith('IF '):
                condition = eval(instruction[3:])
                if condition:
                    continue
                else:
                    break
            elif instruction.startswith('WHILE '):
                condition = eval(instruction[5:])
                while condition:
                    self.execute(bytecode)
            elif instruction.startswith('RETURN '):
                return self.stack.pop()

    def run(self, program: Program):
        bytecode = generate_bytecode(program)
        self.execute(bytecode)