%{
#include<stdio.h>
#include<stdlib.h>
#include<string.h>
#include<math.h>

int yylex();
void yyerror(const char *s);
%}

%union
{
    int num;
    char str[100];
}

%token <num> NUMBER
%token <str> STRING
%token <str> VARIABLE

%token SQRT STRLEN

%type <num> expr

%left '+' '-'
%left '*' '/'

%%

program:
        program line
        |
        ;

line:

        expr '\n'
        {
            printf("Result = %d\n", $1);
        }

        |

        SQRT '(' NUMBER ')' '\n'
        {
            printf("Result = %.0f\n", sqrt($3));
        }

        |

        STRLEN '(' STRING ')' '\n'
        {
            printf("Length = %d\n", (int)strlen($3));
        }

        |

        VARIABLE '\n'
        {
            printf("Valid Variable\n");
        }

        ;



expr:

        expr '+' expr
        {
            $$ = $1 + $3;
        }

        |

        expr '-' expr
        {
            $$ = $1 - $3;
        }

        |

        expr '*' expr
        {
            $$ = $1 * $3;
        }

        |

        expr '/' expr
        {
            $$ = $1 / $3;
        }

        |

        '(' expr ')'
        {
            $$ = $2;
        }

        |

        NUMBER
        {
            $$ = $1;
        }

        ;

%%


void yyerror(const char *s)
{
    printf("Invalid Input\n");
}


int main()
{
    printf("Enter Input:\n");

    yyparse();

    return 0;
}


# go to folder cd F:\lpcc_practical\ass4


# generate yacc files win_bison -d ass4.y


# generate lex file win_flex ass4.l


# compile program gcc ass4.tab.c lex.yy.c -lm


# run program .\a.exe
#Remove-Item (Get-PSReadlineOption).HistorySavePath