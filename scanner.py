import re

# Define language tokens
KEYWORDS = {"int", "if", "else", "return"}
SPECIALS = {";", "{", "}", "(", ")", "=", "-", "==", "/*", "*/"}

# Regex patterns
token_pattern = re.compile(
    r"""
    (//.*?$)                          |  # Single-line comment
    (/\*[\s\S]*?\*/)                  |  # Block comment
    (\bint\b|\bif\b|\belse\b|\breturn\b) |  # Keywords
    ([a-zA-Z_]\w*)                    |  # Identifiers
    (\d+(\.\d+)?)                     |  # Numbers
    (==|=|;|{|}|\(|\)|-)              |  # Special characters
    """,
    re.MULTILINE | re.VERBOSE
)

def scanner(code):
    tokens = []
    for match in token_pattern.finditer(code):
        if match.group(1) or match.group(2):
            # Skip comments
            continue
        elif match.group(3):
            tokens.append(f"<KEYWORD, {match.group(3)}>")
        elif match.group(4):
            tokens.append(f"<IDENTIFIER, {match.group(4)}>")
        elif match.group(5):
            tokens.append(f"<NUMBER, {match.group(5)}>")
        elif match.group(7):
            tokens.append(f"<SPECIAL CHARACTER, {match.group(7)}>")
    return tokens


# Example input
code = """
int main() {
    int x,y;
    // This is a single-line comment
    if (x == 42) {
        /* This is
           a block
           comment */
        x = x-3;
    } else {
        y = 3.1; // Another comment
    }
    return 0;
}
"""

tokens = scanner(code)
for t in tokens:
    print(t)
