%{
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
void yyerror(char *);
int yylex(void);
%}

%union {
    char *str;
    int num;
}

%token <str> ID
%token <num> NUMBER
%token PROGRAM_BEGIN PROGRAM_END INT FLOAT IF ELSE WHILE PLUS MINUS MULTIPLY DIVIDE ASSIGN SEMICOLON COLON 
%token LEFT_PAREN RIGHT_PAREN EQ NE GE LE GT LT COMMA LEFT_BRACE RIGHT_BRACE CHAR SINGLE_QUOTE 

%nonassoc IFX
%nonassoc ELSE
%left     PLUS MINUS
%left     MULTIPLY DIVIDE
%left     EQ NE GT LT GE LE
%%
program:
    PROGRAM_BEGIN declarations statements PROGRAM_END { printf("Program OK\n"); }
    ;

declarations:
    declarations declaration
    | /* empty */
    ;

declaration:
    INT COLON ids SEMICOLON
    | FLOAT COLON ids SEMICOLON
    | CHAR COLON ids SEMICOLON
    ;

ids:
    ID
    | ids COMMA ID
    ;

statements:
    statements statement
    | /* empty */
    ;

statement:
    ID ASSIGN expression SEMICOLON
    | IF LEFT_PAREN expression RIGHT_PAREN statement %prec IFX
    | IF LEFT_PAREN expression RIGHT_PAREN statement ELSE statement
    | WHILE LEFT_PAREN expression RIGHT_PAREN statement
    | LEFT_BRACE statements RIGHT_BRACE
    | '{' statements '}'
    ;

expression:
    expression PLUS term
    | expression MINUS term
    | expression MULTIPLY term
    | expression DIVIDE term
    | expression EQ expression
    | expression NE expression
    | expression GT expression
    | expression LT expression
    | expression GE expression
    | expression LE expression
    | term
    ;

term:
    NUMBER
    | ID
    | SINGLE_QUOTE ID SINGLE_QUOTE
    | LEFT_PAREN expression RIGHT_PAREN
    ;
%%

int main() {
	
    yyparse();
    return 0;
}

void yyerror(char *s) {
    fprintf(stderr, "Error: %s\n", s);
}
