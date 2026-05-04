%{
#include "ass4.tab.h"
#include<stdio.h>
#include<stdlib.h>
#include<string.h>
%}

%%

"sqrt" {
    return SQRT;
}

"strlen" {
    return STRLEN;
}

[0-9]+ {
    yylval.num = atoi(yytext);
    return NUMBER;
}

\"[^\"]*\" {

    strcpy(yylval.str, yytext);

    int len = strlen(yylval.str);

    yylval.str[len-1] = '\0';

    memmove(yylval.str,
            yylval.str + 1,
            len - 1);

    return STRING;
}

[a-zA-Z_][a-zA-Z0-9_]* {

    strcpy(yylval.str, yytext);

    return VARIABLE;
}

[ \t]+ ;

\n {
    return '\n';
}

"+" {
    return '+';
}

"-" {
    return '-';
}

"*" {
    return '*';
}

"/" {
    return '/';
}

"(" {
    return '(';
}

")" {
    return ')';
}

. {
    return yytext[0];
}

%%

int yywrap()
{
    return 1;
}