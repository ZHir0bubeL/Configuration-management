import lark
import json

grammar = r"""
start: value+	

NUM: /00[xX][0-9a-fA-F]+/
NAME: /[a-z][a-z0-9_]*/
STR_:  /[^]]+/

array: "#(" value (", "value)* ")"
strings: "[[" STR_ "]]"

value: strings | NUM | array
%ignore "/+" STR_ "+/"
%ignore /\s/     
"""


class T(lark.Transformer):
    NAME = str
    NUM = str
    STR_ = str

    def strings(self, str_):
        return str_[0]

    def array(self, value):
        return value

    def value(self, value):
        return value[0]

    def start(self, value):
        return value


INPUT = '''
00x45F
[[You change your mind]]
[[Like a girl changed her clothe]]
/+ fdgf trh
fdhgfhh
hdf +/
#([[You be a]], #([[mess]]), /+тут опечатка +/00x42)
'''

IR = dict(
    abc=42,
    def_=[42, 1],
    xyz=dict(key=123))

OUTPUT = '''
45F
"You change your mind"
"Like a girl changed her clothe"
["You be a", "mess", 42]
'''


# Parsers (Combinators, ANTLR, Lark, ...)
def transform(input: str) -> str:
    parser = lark.Lark(grammar)
    treee = parser.parse(input)
    a = T(visit_tokens=True).transform(treee)
    return json.dumps(a)


print(transform(INPUT))
