#!/usr/bin/env python3
"""argcount - Count function arguments in Python files. Zero deps."""
import sys,ast
def main():
    for fn in sys.argv[1:]:
        tree=ast.parse(open(fn).read())
        for node in ast.walk(tree):
            if isinstance(node,(ast.FunctionDef,ast.AsyncFunctionDef)):
                args=len(node.args.args);print(f'{fn}:{node.lineno} {node.name}({args} args)')
if __name__=='__main__':main()
