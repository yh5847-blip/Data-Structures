import textwrap
import ast

class TreeWithoutParent:
    def __init__(self, element, children=None):
        self._element = element
        self._children = children if children else []

    def __str__(self):
        return str(self._element)

    def pretty_print(self, indent=0):
        print('  ' * indent + str(self._element))
        for child in self._children:
            child.pretty_print(indent + 1)


def trees_equal(node1, node2):
    if node1._element != node2._element:
        return False

    if len(node1._children) != len(node2._children):
        return False

    for child1, child2 in zip(node1._children, node2._children):
        if not trees_equal(child1, child2):
            return False

    return True


def ast_dump_to_tree(ast_dump_str):
    # TODO: Please write your code here
    def parse_ast(s):
        s = ' '.join(s.split())
        idx = 0

        def skip_ws():
            nonlocal idx
            while idx < len(s) and s[idx].isspace():
                idx += 1

        def parse_ident():  # characters and _
            nonlocal idx
            start = idx
            while idx < len(s) and (s[idx].isalnum() or s[idx] == '_'):
                idx += 1
            return s[start:idx]

        def parse_str():  # '...' or "..."
            nonlocal idx
            quote = s[idx]
            idx += 1
            start = idx
            while idx < len(s) and s[idx] != quote:
                idx += 1
            res = s[start:idx]
            idx += 1
            return res

        def parse_num():
            nonlocal idx
            start = idx
            if s[idx] == '-':
                idx += 1
            while idx < len(s) and s[idx].isdigit():
                idx += 1
            num_str = s[start:idx]
            return int(num_str)

        def parse_array():
            nonlocal idx
            idx += 1  # skip '['
            arr = []
            skip_ws()
            if idx < len(s) and s[idx] == ']':
                idx += 1
                return arr
            while True:
                skip_ws()
                val = parse_val()
                arr.append(val)
                skip_ws()
                if idx < len(s) and s[idx] == ']':
                    idx += 1
                    break
                elif idx < len(s) and s[idx] == ',':
                    idx += 1
                    continue
                else:
                    raise ValueError(f"Expected ',' or ']' at position {idx}")
            return arr

        def parse_node(node_ident):
            nonlocal idx
            if idx >= len(s) or s[idx] != '(':
                raise ValueError("Expected '(' after node identifier")
            idx += 1  # skip '('
            fields = {}
            skip_ws()
            if idx < len(s) and s[idx] == ')':
                idx += 1
                return {"type": node_ident, "fields": fields}
            while True:
                skip_ws()
                field_name = parse_ident()
                skip_ws()
                if idx >= len(s) or s[idx] != '=':
                    raise ValueError("Expected '=' after field name")
                idx += 1  # skip '='
                skip_ws()
                value = parse_val()
                fields[field_name] = value
                skip_ws()
                if idx < len(s) and s[idx] == ')':
                    idx += 1
                    break
                elif idx < len(s) and s[idx] == ',':
                    idx += 1
                    skip_ws()
                    if idx < len(s) and s[idx] == ')':
                        idx += 1
                        break
                    continue
                else:
                    raise ValueError("Expected ',' or ')' in node")
            return {"type": node_ident, "fields": fields}

        def parse_val():
            nonlocal idx
            skip_ws()
            if idx >= len(s):
                raise ValueError("Unexpected end of input")
            ch = s[idx]
            if ch == '[':
                return parse_array()
            elif ch in "'\"":
                return parse_str()
            elif ch.isdigit() or ch == '-':
                return parse_num()
            elif ch.isalpha():
                ident = parse_ident()
                skip_ws()
                if ident in ("None", "True", "False"):
                    if ident == "None":
                        return None
                    elif ident == "True":
                        return True
                    else:
                        return False
                if idx < len(s) and s[idx] == '(':
                    return parse_node(ident)
                else:
                    return ident
            else:
                raise ValueError(f"Unexpected character '{s[idx]}' at index {idx}")

        return parse_val()

    def node_to_tree(node):
        symbol_map = {
            "Assign": "=",
            "Sub": "-",
            "Add": "+",
            "Mult": "*",
            "Div": "/",
            "Mod": "%",
            "Gt": ">",
            "Lt": "<",
            "GtE": ">=",
            "LtE": "<=",
            "Eq": "==",
            "NotEq": "!=",
            "And": "and",
            "Or": "or",
            "Not": "not",
            "Return": "return",
            "While": "while",
            "If": "if",
            "Compare": "compare"
        }

        if isinstance(node, list):
            return [node_to_tree(child) for child in node]

        if isinstance(node, dict):
            ntype = node.get("type", "")
            fields = node.get("fields", {})

            if ntype == "Compare":
                left = fields.get("left")
                ops = fields.get("ops")
                comps = fields.get("comparators")
                if isinstance(ops, list) and len(ops) == 1 and isinstance(comps, list) and len(comps) == 1:
                    op_tree = node_to_tree(ops[0])
                    left_tree = node_to_tree(left)
                    right_tree = node_to_tree(comps[0])
                    return TreeWithoutParent(op_tree._element, [left_tree, right_tree])

            if ntype == "BinOp":
                left = fields.get("left")
                op = fields.get("op")
                right = fields.get("right")
                op_tree = node_to_tree(op)
                left_tree = node_to_tree(left)
                right_tree = node_to_tree(right)
                return TreeWithoutParent(op_tree._element, [left_tree, right_tree])

            if ntype == "UnaryOp":
                op = fields.get("op")
                operand = fields.get("operand")
                op_tree = node_to_tree(op)
                operand_tree = node_to_tree(operand)
                return TreeWithoutParent(op_tree._element, [operand_tree])

            if ntype == "Name" and "id" in fields:
                return TreeWithoutParent(fields["id"])

            if ntype == "Constant" and "value" in fields:
                return TreeWithoutParent(str(fields["value"]))

            label = symbol_map.get(ntype, ntype)
            children = []
            for key, val in fields.items():
                if isinstance(val, dict):
                    children.append(node_to_tree(val))
                elif isinstance(val, list):
                    for item in val:
                        if isinstance(item, dict):
                            children.append(node_to_tree(item))
            return TreeWithoutParent(label, children)

        return TreeWithoutParent(str(node))

    def assemble_tree_from_parsed(parsed):
        root = TreeWithoutParent("program", [])
        if isinstance(parsed, dict) and parsed.get("type") == "Module":
            body = parsed.get("fields", {}).get("body", [])
            for stmt in body:
                root._children.append(node_to_tree(stmt))
        else:
            root._children.append(node_to_tree(parsed))
        return root
    #main function
    parsed = parse_ast(ast_dump_str)
    return assemble_tree_from_parsed(parsed)


if __name__ == "__main__":
    expected_tree = TreeWithoutParent("program", [
        TreeWithoutParent("while", [
            TreeWithoutParent("!=", [
                TreeWithoutParent("b"),
                TreeWithoutParent("0")
            ]),
            TreeWithoutParent("if", [
                TreeWithoutParent(">", [
                    TreeWithoutParent("a"),
                    TreeWithoutParent("b")
                ]),
                TreeWithoutParent("=", [
                    TreeWithoutParent("a"),
                    TreeWithoutParent("-", [
                        TreeWithoutParent("a"),
                        TreeWithoutParent("b")
                    ])
                ]),
                TreeWithoutParent("=", [
                    TreeWithoutParent("b"),
                    TreeWithoutParent("-", [
                        TreeWithoutParent("b"),
                        TreeWithoutParent("a")
                    ])
                ])
            ])
        ]),
        TreeWithoutParent("return", [
            TreeWithoutParent("a")
        ])
    ])

    source_code = """
        while b != 0:
            if a > b:
                a = a - b
            else:
                b = b - a
        return a
    """
    # Remove extra indentation from the source code
    source_code = textwrap.dedent(source_code)

    # Build the AST using the ast module
    tree = ast.parse(source_code)
    ast_string = ast.dump(tree, indent=3)
    custom_tree = ast_dump_to_tree(ast_string)
    custom_tree.pretty_print()

    assert trees_equal(expected_tree, custom_tree), "The trees do not match!"
