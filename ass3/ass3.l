%{
#include<stdio.h>
#include<string.h>

char symbol[100][100];
char type[100][100];
int count = 0;

void addSymbol(char word[], char token[])
{
    int found = 0;

    for(int i=0; i<count; i++)
    {
        if(strcmp(symbol[i], word) == 0)
        {
            found = 1;
            break;
        }
    }

    if(found == 0)
    {
        strcpy(symbol[count], word);
        strcpy(type[count], token);
        count++;
    }
}
%}

%%

"car"|"house"|"man"|"state"|"ocean"|"country"|"city" {
    printf("%s -> NOUN\n", yytext);
    addSymbol(yytext,"NOUN");
}

"She"|"He"|"We"|"They"|"It"|"she"|"he"|"we"|"they"|"it" {
    printf("%s -> PRONOUN\n", yytext);
    addSymbol(yytext,"PRONOUN");
}

"come"|"go"|"walk"|"did"|"have"|"read"|"write"|"writes" {
    printf("%s -> VERB\n", yytext);
    addSymbol(yytext,"VERB");
}

"pretty"|"old"|"blue"|"smart" {
    printf("%s -> ADJECTIVE\n", yytext);
    addSymbol(yytext,"ADJECTIVE");
}

"beautifully"|"brightly"|"calmly" {
    printf("%s -> ADVERB\n", yytext);
    addSymbol(yytext,"ADVERB");
}

"by"|"with"|"about"|"until" {
    printf("%s -> PREPOSITION\n", yytext);
    addSymbol(yytext,"PREPOSITION");
}

"and"|"but"|"or"|"while"|"because" {
    printf("%s -> CONJUNCTION\n", yytext);
    addSymbol(yytext,"CONJUNCTION");
}

"Oh"|"Wow"|"Oops" {
    printf("%s -> INTERJECTION\n", yytext);
    addSymbol(yytext,"INTERJECTION");
}

"int"|"float"|"char"|"if"|"else"|"while"|"for"|"return"|"printf" {
    printf("%s -> KEYWORD\n", yytext);
    addSymbol(yytext,"KEYWORD");
}

"%d"|"%f"|"%c"|"%s" {
    printf("%s -> FORMAT SPECIFIER\n", yytext);
    addSymbol(yytext,"FORMAT SPECIFIER");
}

[0-9]+"."[0-9]+ {
    printf("%s -> FLOAT\n", yytext);
    addSymbol(yytext,"FLOAT");
}

[0-9]+ {
    printf("%s -> INTEGER\n", yytext);
    addSymbol(yytext,"INTEGER");
}

[a-zA-Z_][a-zA-Z0-9_]* {
    printf("%s -> IDENTIFIER\n", yytext);
    addSymbol(yytext,"IDENTIFIER");
}

"+"|"-"|"*"|"/"|"%" {
    printf("%s -> ARITHMETIC OPERATOR\n", yytext);
    addSymbol(yytext,"ARITHMETIC OPERATOR");
}

"&&"|"||" {
    printf("%s -> LOGICAL OPERATOR\n", yytext);
    addSymbol(yytext,"LOGICAL OPERATOR");
}

"<="|">="|"=="|"<"|">"|"=" {
    printf("%s -> RELATIONAL OPERATOR\n", yytext);
    addSymbol(yytext,"RELATIONAL OPERATOR");
}

";"|","|"("|")"|"{"|"}"|"["|"]"|"#" {
    printf("%s -> PUNCTUATION SYMBOL\n", yytext);
    addSymbol(yytext,"PUNCTUATION");
}

\".*\" {
    printf("%s -> STRING\n", yytext);
    addSymbol(yytext,"STRING");
}

[ \t\n]+ ;

. {
    printf("%s -> INVALID TOKEN\n", yytext);
}

%%

int main()
{
    printf("Enter Input:\n");
    yylex();

    printf("\n\nSYMBOL TABLE\n");
    printf("Index\tToken\tType\n");

    for(int i=0; i<count; i++)
    {
        printf("%d\t%s\t%s\n", i+1, symbol[i], type[i]);
    }

    return 0;
}

int yywrap()
{
    return 1;
}

#Remove-Item (Get-PSReadlineOption).HistorySavePath