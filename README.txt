PROJECT 1 - SIMPLE GRAMMAR

Grammar used:
Program -> Statement*
Statement -> Assignment | PrintStatement
Assignment -> ID = Expression ;
PrintStatement -> print ( Expression ) ;
Expression -> Term { (+ | -) Term }
Term -> Factor { (* | /) Factor }
Factor -> ID | NUMBER | ( Expression )

Example:
x = 10 + 5;
y = x * 2;
print(y);

Run: python main.py
