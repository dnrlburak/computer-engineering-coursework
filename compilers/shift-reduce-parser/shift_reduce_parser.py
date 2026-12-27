import re

class ShiftReduceParser:
    def __init__(self):
        
        self.rules = {
            1: ('E', ['E', '+', 'T']),
            2: ('E', ['T']),
            3: ('T', ['T', '*', 'F']),
            4: ('T', ['F']),
            5: ('F', ['(', 'E', ')']),
            6: ('F', ['id'])
        }

        
        self.action = {
            0: {'id': 'S5', '(': 'S4'},
            1: {'+': 'S6', '$': 'ACCEPT'},
            2: {'+': 'R2', '*': 'S7', ')': 'R2', '$': 'R2'},
            3: {'+': 'R4', '*': 'R4', ')': 'R4', '$': 'R4'},
            4: {'id': 'S5', '(': 'S4'},
            5: {'+': 'R6', '*': 'R6', ')': 'R6', '$': 'R6'},
            6: {'id': 'S5', '(': 'S4'},
            7: {'id': 'S5', '(': 'S4'},
            8: {'+': 'S6', ')': 'S11'},
            9: {'+': 'R1', '*': 'S7', ')': 'R1', '$': 'R1'},
            10: {'+': 'R3', '*': 'R3', ')': 'R3', '$': 'R3'},
            11: {'+': 'R5', '*': 'R5', ')': 'R5', '$': 'R5'}
        }
        self.goto = {
            0: {'E': 1, 'T': 2, 'F': 3},
            4: {'E': 8, 'T': 2, 'F': 3},
            6: {'T': 9, 'F': 3},
            7: {'F': 10}
        }

    def tokenize(self, input_string):
        
        token_pattern = r'\w+|\+|\*|\(|\)|\$'
        return re.findall(token_pattern, input_string)

    def parse(self, tokens):
        stack = [0]  
        pointer = 0  

        while True:
            state = stack[-1]
            current_token = tokens[pointer] if pointer < len(tokens) else '$'

            
            action = self.action.get(state, {}).get(current_token, None)

            if action is None:
                print("INVALID string entered. SYNTAX ERROR!")
                return False

            if action == 'ACCEPT':
                print("VALID string entered. ACCEPTED!")
                return True

            if action.startswith('S'):
               
                next_state = int(action[1:])
                stack.append(current_token)
                stack.append(next_state)
                pointer += 1

            elif action.startswith('R'):
             
                rule_num = int(action[1:])
                lhs, rhs = self.rules[rule_num]
                for _ in range(len(rhs) * 2):
                    stack.pop()
                state = stack[-1]
                stack.append(lhs)
                stack.append(self.goto[state][lhs])



if __name__ == "__main__":
    parser = ShiftReduceParser()
    input_string = input("Enter your string: ")
    tokens = parser.tokenize(input_string) + ['$']
    parser.parse(tokens)

