import re
from dataclasses import dataclass
from enum import Enum

class TokenType(Enum):
    ID='ID'; NUMBER='NUMBER'; PRINT='PRINT'
    PLUS='PLUS'; MINUS='MINUS'; MULTIPLY='MULTIPLY'; DIVIDE='DIVIDE'; ASSIGN='ASSIGN'
    LPAREN='LPAREN'; RPAREN='RPAREN'; SEMICOLON='SEMICOLON'; EOF='EOF'

@dataclass
class Token:
    type: TokenType
    value: str
    line: int
    column: int
    def __repr__(self):
        return f"Token({self.type.value}, '{self.value}', line={self.line}, col={self.column})"

class Scanner:
    token_re = re.compile(r'\s+|//[^\n]*|print\b|[A-Za-z_][A-Za-z0-9_]*|\d+(?:\.\d+)?|[+\-*/=();]|.', re.MULTILINE)
    def scan(self, source):
        tokens=[]; line=1; col=1
        for m in self.token_re.finditer(source):
            v=m.group(0)
            if v.isspace():
                if '\n' in v:
                    parts=v.split('\n'); line += len(parts)-1; col=len(parts[-1])+1
                else: col += len(v)
                continue
            start_line, start_col=line,col
            if v.startswith('//'):
                col += len(v); continue
            if v=='print': t=TokenType.PRINT
            elif re.fullmatch(r'[A-Za-z_][A-Za-z0-9_]*',v): t=TokenType.ID
            elif re.fullmatch(r'\d+(?:\.\d+)?',v): t=TokenType.NUMBER
            else:
                t={'+':TokenType.PLUS,'-':TokenType.MINUS,'*':TokenType.MULTIPLY,'/':TokenType.DIVIDE,
                   '=':TokenType.ASSIGN,'(':TokenType.LPAREN,')':TokenType.RPAREN,';':TokenType.SEMICOLON}.get(v)
                if t is None: raise SyntaxError(f"Lexical Error: unexpected character {v!r} at line {start_line}, column {start_col}")
            tokens.append(Token(t,v,start_line,start_col)); col += len(v)
        tokens.append(Token(TokenType.EOF,'',line,col)); return tokens
