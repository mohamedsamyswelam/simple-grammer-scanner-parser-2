from scanner import TokenType

class Parser:
    # Program -> Statement*
    # Statement -> Assignment | PrintStatement
    # Assignment -> ID = Expression ;
    # PrintStatement -> print ( Expression ) ;
    # Expression -> Term { (+|-) Term }
    # Term -> Factor { (*|/) Factor }
    # Factor -> ID | NUMBER | ( Expression )
    def __init__(self,tokens): self.tokens=tokens; self.pos=0
    def current(self): return self.tokens[self.pos]
    def match(self,t):
        if self.current().type==t: self.pos+=1; return True
        return False
    def consume(self,t,msg):
        if self.current().type!=t:
            x=self.current(); raise SyntaxError(f"Syntax Error at line {x.line}, column {x.column}: {msg}")
        self.pos+=1
    def parse(self):
        while self.current().type != TokenType.EOF: self.statement()
        return True
    def statement(self):
        if self.current().type==TokenType.PRINT: self.print_stmt()
        elif self.current().type==TokenType.ID: self.assignment()
        else: self.error('Expected assignment or print statement.')
    def assignment(self):
        self.consume(TokenType.ID,'Expected identifier.'); self.consume(TokenType.ASSIGN,"Expected '=' after identifier.")
        self.expression(); self.consume(TokenType.SEMICOLON,"Expected ';' after expression.")
    def print_stmt(self):
        self.consume(TokenType.PRINT,"Expected 'print'."); self.consume(TokenType.LPAREN,"Expected '('.")
        self.expression(); self.consume(TokenType.RPAREN,"Expected ')'."); self.consume(TokenType.SEMICOLON,"Expected ';'.")
    def expression(self):
        self.term()
        while self.match(TokenType.PLUS) or self.match(TokenType.MINUS): self.term()
    def term(self):
        self.factor()
        while self.match(TokenType.MULTIPLY) or self.match(TokenType.DIVIDE): self.factor()
    def factor(self):
        if self.match(TokenType.ID) or self.match(TokenType.NUMBER): return
        if self.match(TokenType.LPAREN):
            self.expression(); self.consume(TokenType.RPAREN,"Expected ')'."); return
        self.error('Expected identifier, number, or expression in parentheses.')
    def error(self,msg):
        x=self.current(); raise SyntaxError(f"Syntax Error at line {x.line}, column {x.column}: {msg}")
