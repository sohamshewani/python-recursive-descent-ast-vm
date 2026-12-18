from .ast import Program, Expression, Number, Addition, Subtraction, Multiplication, Division, LessThan, GreaterThan, Equal, NotEqual, And, Or, Not, Variable, FunctionCall, Assignment, Block, If, While, Return
from .errors import SyntaxError
from .codegen import generate_bytecode
from .interpreter import interpret
from typing import List, Union, Optional, Any


class Parser:
    def __init__(self, input_string: str):
        self.input_string = input_string
        self.position = 0
        self.tokens = self.tokenize(input_string)
        self.current_token = self.tokens[0]
        self.next_token()

    def tokenize(self, input_string: str) -> List[str]:
        # Tokenization logic goes here
        raise NotImplementedError

    def next_token(self) -> None:
        if self.position < len(self.tokens) - 1:
            self.position += 1
            self.current_token = self.tokens[self.position]
        else:
            self.current_token = None

    def parse(self) -> Union[Program, None]:
        try:
            return self.program()
        except SyntaxError:
            return None

    def program(self) -> Program:
        statements = self.statement_list()
        return Program(statements)

    def statement_list(self) -> List[Union[Expression, Block]]:
        statements = []
        while self.current_token is not None:
            if self.current_token.type == 'END':
                break
            statements.append(self.statement())
        return statements

    def statement(self) -> Union[Expression, Block]:
        if self.current_token.type == 'IF':
            return self.if_statement()
        elif self.current_token.type == 'WHILE':
            return self.while_statement()
        else:
            return self.expression()

    def if_statement(self) -> If:
        self.next_token()
        condition = self.expression()
        if_blocks = self.block()
        else_blocks = self.block()
        return If(condition, if_blocks, else_blocks)

    def while_statement(self) -> While:
        self.next_token()
        condition = self.expression()
        body = self.block()
        return While(condition, body)

    def block(self) -> Block:
        self.next_token()
        statements = self.statement_list()
        return Block(statements)

    def expression(self) -> Expression:
        return self.additive_expression()

    def additive_expression(self) -> Union[Addition, Subtraction, Number]:
        left = self.multiplicative_expression()
        while self.current_token is not None and self.current_token.type in ['PLUS', 'MINUS']:
            op = self.current_token.value
            self.next_token()
            right = self.multiplicative_expression()
            if op == '+':
                left = Addition(left, right)
            elif op == '-':
                left = Subtraction(left, right)
        return left

    def multiplicative_expression(self) -> Union[Multiplication, Division, Number]:
        left = self.unary_expression()
        while self.current_token is not None and self.current_token.type in ['STAR', 'SLASH']:
            op = self.current_token.value
            self.next_token()
            right = self.unary_expression()
            if op == '*':
                left = Multiplication(left, right)
            elif op == '/':
                left = Division(left, right)
        return left

    def unary_expression(self) -> Union[Number, Addition, Subtraction, LessThan, GreaterThan, Equal, NotEqual, And, Or, Not, Variable, FunctionCall, Assignment, Block, If, While, Return]:
        if self.current_token.type == 'PLUS':
            self.next_token()
            return Addition(Number(0), self.factor())
        elif self.current_token.type == 'MINUS':
            self.next_token()
            return Subtraction(Number(0), self.factor())
        elif self.current_token.type == 'NOT':
            self.next_token()
            return Not(self.unary_expression())
        elif self.current_token.type == 'LESS_THAN':
            self.next_token()
            return LessThan(self.factor(), self.factor())
        elif self.current_token.type == 'GREATER_THAN':
            self.next_token()
            return GreaterThan(self.factor(), self.factor())
        elif self.current_token.type == 'EQUAL':
            self.next_token()
            return Equal(self.factor(), self.factor())
        elif self.current_token.type == 'NOT_EQUAL':
            self.next_token()
            return NotEqual(self.factor(), self.factor())
        elif self.current_token.type == 'AND':
            self.next_token()
            return And(self.unary_expression(), self.unary_expression())
        elif self.current_token.type == 'OR':
            self.next_token()
            return Or(self.unary_expression(), self.unary_expression())
        elif self.current_token.type == 'NOT':
            self.next_token()
            return Not(self.unary_expression())
        elif self.current_token.type == 'IDENTIFIER':
            identifier = self.current_token.value
            self.next_token()
            return Variable(identifier)
        elif self.current_token.type == 'FUNCTION':
            self.next_token()
            name = self.current_token.value
            self.next_token()
            arguments = self.arguments()
            body = self.block()
            return FunctionCall(name, arguments, body)
        elif self.current_token.type == 'ASSIGN':
            self.next_token()
            identifier = self.current_token.value
            self.next_token()
            value = self.expression()
            return Assignment(identifier, value)
        elif self.current_token.type == 'BLOCK':
            self.next_token()
            return self.block()
        elif self.current_token.type == 'IF':
            return self.if_statement()
        elif self.current_token.type == 'WHILE':
            return self.while_statement()
        elif self.current_token.type == 'RETURN':
            self.next_token()
            return Return(self.expression())
        else:
            return self.factor()

    def factor(self) -> Union[Number, Addition, Subtraction, LessThan, GreaterThan, Equal, NotEqual, And, Or, Not, Variable, FunctionCall, Assignment, Block, If, While, Return]:
        if self.current_token.type == 'NUMBER':
            value = self.current_token.value
            self.next_token()
            return Number(value)
        elif self.current_token.type == 'MINUS':
            self.next_token()
            return Subtraction(Number(0), self.factor())
        elif self.current_token.type == 'PLUS':
            self.next_token()
            return Addition(Number(0), self.factor())
        elif self.current_token.type == 'NOT':
            self.next_token()
            return Not(self.factor())
        elif self.current_token.type == 'LESS_THAN':
            self.next_token()
            return LessThan(self.factor(), self.factor())
        elif self.current_token.type == 'GREATER_THAN':
            self.next_token()
            return GreaterThan(self.factor(), self.factor())
        elif self.current_token.type == 'EQUAL':
            self.next_token()
            return Equal(self.factor(), self.factor())
        elif self.current_token.type == 'NOT_EQUAL':
            self.next_token()
            return NotEqual(self.factor(), self.factor())
        elif self.current_token.type == 'AND':
            self.next_token()
            return And(self.factor(), self.factor())
        elif self.current_token.type == 'OR':
            self.next_token()
            return Or(self.factor(), self.factor())
        elif self.current_token.type == 'NOT':
            self.next_token()
            return Not(self.factor())
        elif self.current_token.type == 'IDENTIFIER':
            identifier = self.current_token.value
            self.next_token()
            return Variable(identifier)
        elif self.current_token.type == 'FUNCTION':
            self.next_token()
            name = self.current_token.value
            self.next_token()
            arguments = self.arguments()
            body = self.block()
            return FunctionCall(name, arguments, body)
        elif self.current_token.type == 'ASSIGN':
            self.next_token()
            identifier = self.current_token.value
            self.next_token()
            value = self.expression()
            return Assignment(identifier, value)
        elif self.current_token.type == 'BLOCK':
            self.next_token()
            return self.block()
        elif self.current_token.type == 'IF':
            return self.if_statement()
        elif self.current_token.type == 'WHILE':
            return self.while_statement()
        elif self.current_token.type == 'RETURN':
            self.next_token()
            return Return(self.expression())
        else:
            raise SyntaxError('Unexpected token', self.current_token)

    def arguments(self) -> List[Expression]:
        arguments = []
        if self.current_token is not None and self.current_token.type != 'COMMA':
            arguments.append(self.expression())
            while self.current_token is not None and self.current_token.type == 'COMMA':
                self.next_token()
                arguments.append(self.expression())
        return arguments