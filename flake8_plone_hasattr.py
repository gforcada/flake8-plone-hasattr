import ast


class PloneHasattrChecker:
    name = 'flake8_plone_hasattr'
    version = '0.2'
    message = (
        'P002 found "hasattr", consider replacing it with '
        '"getattr" to avoid exception swallowing'
    )

    def __init__(self, tree, lines):
        self.tree = tree
        self.lines = lines

    def run(self):
        for node in ast.walk(self.tree):
            if (
                isinstance(node, ast.Call)
                and isinstance(node.func, ast.Name)
                and node.func.id == 'hasattr'
            ):
                name = node.func
                # AST offsets are UTF-8 byte offsets, whereas Flake8 reports
                # columns in characters.
                line = self.lines[name.lineno - 1]
                column = len(line.encode('utf-8')[: name.col_offset].decode('utf-8'))
                yield name.lineno, column, self.message, type(self)
