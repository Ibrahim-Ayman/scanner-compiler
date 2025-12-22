class Parser:
    def __init__(self, tokens):
        self.tokens = tokens
        self.pos = 0

    # Helpers
    def peek(self):
        if self.pos < len(self.tokens):
            return self.tokens[self.pos]
        return ("EOF", "EOF")

    def advance(self):
        tok = self.peek()
        self.pos += 1
        return tok

    def match(self, type_, value=None):
        tok = self.peek()
        if tok[0] == type_ and (value is None or tok[1] == value):
            return self.advance()
        raise Exception(f"Syntax Error: expected {type_} {value}, got {tok}")

    # Entry
    def parse(self):
        items = []
        while self.peek()[0] != "EOF":
            items.append(self.function())
        return ("Program", items)

    # Function Declaration: int main() { ... }
    def function(self):
        ret_type = self.match("KEYWORD")        # int
        name = self.match("IDENTIFIER")         # main
        self.match("SPECIAL", "(")
        self.match("SPECIAL", ")")
        self.match("SPECIAL", "{")
        body = self.block()
        self.match("SPECIAL", "}")
        return ("Function", ret_type[1], name[1], body)

    # Block { stmt* }
    def block(self):
        stmts = []
        while self.peek()[1] != "}":
            stmts.append(self.statement())
        return stmts

    # Statements
    def statement(self):
        tok = self.peek()

        if tok[0] == "KEYWORD" and tok[1] in ("int", "float", "double"):
            return self.declaration()

        if tok[0] == "KEYWORD" and tok[1] == "return":
            return self.return_stmt()

        if tok[0] == "KEYWORD" and tok[1] == "if":
            return self.if_stmt()

        if tok[0] == "IDENTIFIER":
            return self.assignment()

        raise Exception(f"Unexpected statement: {tok}")

    # int x,y;
    def declaration(self):
        dtype = self.match("KEYWORD")[1]
        vars_list = []

        vars_list.append(self.match("IDENTIFIER")[1])

        while self.peek()[1] == ",":
            self.match("SPECIAL", ",")
            vars_list.append(self.match("IDENTIFIER")[1])

        self.match("SPECIAL", ";")
        return ("VarDecl", dtype, vars_list)

    # x = 5 + 3;
    def assignment(self):
        name = self.match("IDENTIFIER")[1]
        self.match("OPERATOR", "=")
        expr = self.expression()
        self.match("SPECIAL", ";")
        return ("Assign", name, expr)

    # return expr;
    def return_stmt(self):
        self.match("KEYWORD", "return")
        expr = self.expression()
        self.match("SPECIAL", ";")
        return ("Return", expr)

    # if (expr) { block } else { block }
    def if_stmt(self):
        self.match("KEYWORD", "if")
        self.match("SPECIAL", "(")
        cond = self.expression()
        self.match("SPECIAL", ")")

        self.match("SPECIAL", "{")
        then_block = self.block()
        self.match("SPECIAL", "}")

        else_block = None
        if self.peek()[0] == "KEYWORD" and self.peek()[1] == "else":
            self.advance()
            self.match("SPECIAL", "{")
            else_block = self.block()
            self.match("SPECIAL", "}")

        return ("If", cond, then_block, else_block)

    # -------- Expression Parser --------
    # precedence: comparison > additive > multiplicative > primary

    """    +
          / \
          5  *
            / \
            3   2
        ("BinaryOp", "+",
        ("Value", 5),
        ("BinaryOp", "*", ("Value", 3), ("Value", 2))
    )
    """
    def expression(self):
        return self.comparison()

    def comparison(self):
        left = self.additive()
        while self.peek()[1] in ("==", "!=", "<", ">", "<=", ">="):
            op = self.advance()[1]
            right = self.additive()
            left = ("BinaryOp", op, left, right)
        return left

    def additive(self):
        left = self.multiplicative()
        while self.peek()[1] in ("+", "-"):
            op = self.advance()[1]
            right = self.multiplicative()
            left = ("BinaryOp", op, left, right)
        return left

    def multiplicative(self):
        left = self.primary()
        while self.peek()[1] in ("*", "/", "%"):
            op = self.advance()[1]
            right = self.primary()
            left = ("BinaryOp", op, left, right)
        return left

    def primary(self):
        tok = self.advance()
        if tok[0] in ("NUMBER", "IDENTIFIER"):
            return ("Value", tok[1])
        raise Exception(f"Unexpected primary: {tok}")
    
def print_tree(node, indent=0):
        if isinstance(node, tuple):
            print("  " * indent + str(node[0]))
            for elem in node[1:]:
                print_tree(elem, indent + 1)
        elif isinstance(node, list):
            for elem in node:
                print_tree(elem, indent)
        else:
            print("  " * indent + str(node))