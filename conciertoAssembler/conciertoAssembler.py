import sys

MAX_UINT = 0xffff
MIN_UINT = 0x0000
MAX_SINT = 0x7fff
MIN_SINT = 0xffff
MNEMONICS = {}
ALIASES = {}



class Program:

    # Objects have their own label and constant namespace

    def __init__(self, file_path: str):
        self.file_path = file_path
        self.definitions = {}


    def addDefinition(self, ): 
        ... #TODO


    def DLiteral(self, arg):
        ...

    def literal(self, literal) -> tuple|bool:
        '''Takes `literal` and returns a list of `[is_literal: True, literal]` if a valid literal or `False` if not.'''
        if literal in self.definitions: # if argument is a constant or label
            return (True, self.definitions[literal])

        try:
            if int(literal, 0) < 0xffff

        elif type(literal) is str:
            ...
        ...

