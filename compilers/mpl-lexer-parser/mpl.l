%{
#include "y.tab.h"
#include <string.h>
%}

%%
"begin"           return PROGRAM_BEGIN;
"end"             return PROGRAM_END;
"int"             return INT;
"float"           return FLOAT;
"char"            return CHAR;
"if"              return IF;
"else"            return ELSE;
"while"           return WHILE;
"=="             return EQ;
"!="             return NE;
">="             return GE;
"<="             return LE;
">"              return GT;
"<"              return LT;
":"              return COLON;
"("              return LEFT_PAREN;
")"              return RIGHT_PAREN;
"{"              return LEFT_BRACE;
"}"              return RIGHT_BRACE;
","               return COMMA;
"'"               return SINGLE_QUOTE;
[0-9]+\.[0-9]*    { yylval.num = atof(yytext); return NUMBER; }
\.[0-9]+          { yylval.num = atof(yytext); return NUMBER; }
[0-9]+            { yylval.num = atoi(yytext); return NUMBER; }
[a-zA-Z][a-zA-Z0-9]* { yylval.str = strdup(yytext); return ID; }
"+"               return PLUS;
"-"               return MINUS;
"*"               return MULTIPLY;
"/"               return DIVIDE;
"="               return ASSIGN;
";"               return SEMICOLON;
[ \t]             ; /* Ignore whitespace */
[ \n]             ; /* Ignore whitespace and newlines*/
.                 { printf("Unknown character: %s\n", yytext); }

%%

int yywrap() {
    return 1;
}
