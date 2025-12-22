import re
from parser import Parser , print_tree
from scanner import scanner


def main() : 
    code = r"""
    int main() {
    int x,y ;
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

    scanner1 = scanner(code)  
    tokens = scanner1.tokenize()  ### tokens 
    for t in tokens:
        print(t)

    parser = Parser(tokens)
    tree = parser.parse()
    print_tree(tree)



if __name__ == '__main__' : 
    main()