
init -1 python:

    class Pattern:

        # Pattern is a class containing template matrix for generating Tilemaps
        # It has pattern, starting position and length modifier
        # And an option to generate copy of matrix

        def __init__(self, key :str, pattern :list[list[str]], start :tuple, len_mod :float=1.0) -> None:
            
            self.key = key
            self.pattern = pattern
            self.start = start
            self.len_mod = len_mod


        def generate_copy(self) -> list[list[str]]:

            # Generates copy of a pattern matrix
            # Called in Tilemap generation process

            cpy = [[self.pattern[i][j] for j in range(len(self.pattern[0]))] for i in range(len(self.pattern))]

            return cpy



    class PatternPack:
        
        # PatternPack is a dictionary of Patterns and a list of its keys
        # That can be used in a certain Ambient

        def __init__(self, patterns :list[Pattern], keys :list[str]) -> None:
            self.patterns = patterns
            self.keys = keys


        def random_pattern(self) -> Pattern:

            # Returns a random pattern

            return self.patterns[random.choice(self.keys)]

    class PatternManager:

        # Manages Patterns that are in game
        # Keeps Patterns in a dictionary
        # Has CRUD functions for that dicrionary

        def __init__(self) -> None:
            self.patterns = {}


        def add_pattern(self, key :str, pattern :list[list[str]], start :tuple) -> Pattern:
            
            # Creates new Pattern and adds it to the dictionary
            # Then returns that Pattern

            self.patterns[key] = Pattern(key,pattern,start)
            
            return self.patterns[key]


        def make_pack(self, pkeys :list[str]) -> PatternPack:

            # Creates a Pattern Pack given pattern keys
            # If no keys are given, all patterns are used 
            # Returns that pack
            if not len(pkeys):
                pkeys = [key for key in self.patterns]


            pttrns = {key:self.patterns[key] for key in pkeys}
            
            return PatternPack(pttrns, pkeys)

