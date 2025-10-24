import re

# C++ Keywords
KEYWORDS = {
    "int", "float", "double", "char", "void", "bool", "long", "short", "string",
    "if", "else", "for", "while", "do", "switch", "case", "break", "continue",
    "return", "class", "struct", "public", "private", "protected", "static",
    "const", "true", "false", "new", "delete", "this", "namespace", "using",
    "include", "template", "typename", "virtual", "try", "catch", "throw",
    "operator", "sizeof", "enum", "default"
}

# Token regex pattern
token_pattern = re.compile(
    r"""
    (//[^\n]*)                             | # single-line comment
    (/\*[\s\S]*?\*/)                       | # multi-line comment
    ("(?:\\.|[^"\\])*")                    | # string literal
    ('(?:\\.|[^'\\])*')                    | # character literal
    (\b(?:""" + "|".join(KEYWORDS) + r""")\b) | # keywords
    ([a-zA-Z_]\w*)                         | # identifiers
    (\d+\.\d+([eE][+-]?\d+)?|\d+[eE][+-]?\d+|\d+) | # numbers
    (==|!=|<=|>=|\+\+|--|&&|\|\||<<|>>|\+=|-=|\*=|/=|%=) | # multi-char operators
    ([+\-*/%<>=!&|^~?:;.,{}\[\]()#])       | # single-char operators / specials
    """,
    re.VERBOSE
)

def cpp_scanner(code):
    tokens = []
    for match in token_pattern.finditer(code):
        if match.group(1) or match.group(2):
            continue  # skip comments
        elif match.group(3):
            tokens.append(f"<STRING, {match.group(3)}>")
        elif match.group(4):
            tokens.append(f"<CHAR, {match.group(4)}>")
        elif match.group(5):
            tokens.append(f"<KEYWORD, {match.group(5)}>")
        elif match.group(6):
            tokens.append(f"<IDENTIFIER, {match.group(6)}>")
        elif match.group(7):
            tokens.append(f"<NUMBER, {match.group(7)}>")
        elif match.group(9):
            tokens.append(f"<OPERATOR, {match.group(9)}>")
        elif match.group(10):
            tokens.append(f"<SPECIAL, {match.group(10)}>")
    return tokens


# 🧪 Example: more complex C++ code
code = r"""
#include <iostream>
using namespace std;

class Test {
public:
    int add(int a, int b) {
        return a + b;
    }
private:
    double value = 3.14;
};

int main() {
    Test t;
    int x = 42, y = 5;
    if (x >= y && y != 0) {
        cout << "Result: " << t.add(x, y) << endl;
    } else {
        cout << "Invalid" << endl;
    }
    return 0;
}
"""

tokens = cpp_scanner(code)
for t in tokens:
    print(t)
