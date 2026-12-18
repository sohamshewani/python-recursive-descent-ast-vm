class Program:
    def __init__(self, statements: List[Union[Expression, Block]]):
        self.statements = statements

    def __repr__(self):
        return f'Program({self.statements!r})'


class Expression:
    pass

class Number(Expression):
    def __init__(self, value: int):
        self.value = value

    def __repr__(self):
        return f'Number({self.value})'

class Addition(Expression):
    def __init__(self, left: Expression, right: Expression):
        self.left = left
        self.right = right

    def __repr__(self):
        return f'Addition({self.left!r}, {self.right!r})'

class Subtraction(Expression):
    def __init__(self, left: Expression, right: Expression):
        self.left = left
        self.right = right

    def __repr__(self):
        return f'Subtraction({self.left!r}, {self.right!r})'

class Multiplication(Expression):
    def __init__(self, left: Expression, right: Expression):
        self.left = left
        self.right = right

    def __repr__(self):
        return f'Multiplication({self.left!r}, {self.right!r})'

class Division(Expression):
    def __init__(self, left: Expression, right: Expression):
        self.left = left
        self.right = right

    def __repr__(self):
        return f'Division({self.left!r}, {self.right!r})'

class LessThan(Expression):
    def __init__(self, left: Expression, right: Expression):
        self.left = left
        self.right = right

    def __repr__(self):
        return f'LessThan({self.left!r}, {self.right!r})'

class GreaterThan(Expression):
    def __init__(self, left: Expression, right: Expression):
        self.left = left
        self.right = right

    def __repr__(self):
        return f'GreaterThan({self.left!r}, {self.right!r})'

class Equal(Expression):
    def __init__(self, left: Expression, right: Expression):
        self.left = left
        self.right = right

    def __repr__(self):
        return f'Equal({self.left!r}, {self.right!r})'

class NotEqual(Expression):
    def __init__(self, left: Expression, right: Expression):
        self.left = left
        self.right = right

    def __repr__(self):
        return f'NotEqual({self.left!r}, {self.right!r})'

class And(Expression):
    def __init__(self, left: Expression, right: Expression):
        self.left = left
        self.right = right

    def __repr__(self):
        return f'And({self.left!r}, {self.right!r})'

class Or(Expression):
    def __init__(self, left: Expression, right: Expression):
        self.left = left
        self.right = right

    def __repr__(self):
        return f'Or({self.left!r}, {self.right!r})'

class Not(Expression):
    def __init__(self, expression: Expression):
        self.expression = expression

    def __repr__(self):
        return f'Not({self.expression!r})'

class Variable(Expression):
    def __init__(self, name: str):
        self.name = name

    def __repr__(self):
        return f'Variable({self.name!r})'

class FunctionCall(Expression):
    def __init__(self, name: str, arguments: List[Expression], body: Block):
        self.name = name
        self.arguments = arguments
        self.body = body

    def __repr__(self):
        return f'FunctionCall({self.name!r}, {self.arguments!r}, {self.body!r})'

class Assignment(Expression):
    def __init__(self, name: str, value: Expression):
        self.name = name
        self.value = value

    def __repr__(self):
        return f'Assignment({self.name!r}, {self.value!r})'

class Block(Expression):
    def __init__(self, statements: List[Union[Expression, Block]]):
        self.statements = statements

    def __repr__(self):
        return f'Block({self.statements!r})'

class If(Expression):
    def __init__(self, condition: Expression, if_blocks: Block, else_blocks: Block):
        self.condition = condition
        self.if_blocks = if_blocks
        self.else_blocks = else_blocks

    def __repr__(self):
        return f'If({self.condition!r}, {self.if_blocks!r}, {self.else_blocks!r})'

class While(Expression):
    def __init__(self, condition: Expression, body: Block):
        self.condition = condition
        self.body = body

    def __repr__(self):
        return f'While({self.condition!r}, {self.body!r})'

class Return(Expression):
    def __init__(self, value: Expression):
        self.value = value

    def __repr__(self):
        return f'Return({self.value!r})'