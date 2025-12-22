import re 
class scanner:
    def __init__(self,code):
        self.code = code
        pass
    def tokenize(self):

        TOKEN_SPEC = [
        ("BLOCK_COMMENT",   r"/\*[\s\S]*?\*/"),
        ("COMMENT",         r"//.*"),
        ("KEYWORD",         r"\b(int|float|double|if|else|while|for|return|void|char)\b"),
        ("IDENTIFIER",      r"[A-Za-z_][A-Za-z0-9_]*"),
        ("NUMBER",          r"\b\d+(\.\d+)?\b"),
        ("OPERATOR",        r"(==|!=|<=|>=|\+|-|\*|/|=)"),
        ("SPECIAL",         r"[{}();,]"),
        ("SKIP",            r"[ \t\n]+"),
        ("MISMATCH",        r"."),
    ]
        
        tok_regex = "|".join(f"(?P<{name}>{regex})" for name, regex in TOKEN_SPEC)
        scanner = re.compile(tok_regex)
        
        tokens = []
        for m in scanner.finditer(self.code):
            kind = m.lastgroup
            value = m.group()

            if kind in ("COMMENT", "BLOCK_COMMENT", "SKIP"):
                continue
            if kind == "MISMATCH":
                raise Exception(f"Unexpected character: {value}")

            tokens.append((kind, value))

        return tokens