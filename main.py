from scanner import Scanner
from parser import Parser

print('=== SIMPLE GRAMMAR: SCANNER + PARSER ===')
print('Enter code; type END on a separate line to finish.\n')
lines=[]
while True:
    line=input()
    if line.strip()=='END': break
    lines.append(line)
source='\n'.join(lines)
try:
    tokens=Scanner().scan(source)
    print('\n--- TOKENS ---')
    for t in tokens: print(t)
    Parser(tokens).parse()
    print('\nRESULT: VALID')
except (SyntaxError, Exception) as e:
    print(f'\nRESULT: INVALID\n{e}')
