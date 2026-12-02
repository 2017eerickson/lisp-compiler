from collections import deque

# parse(["(", "a", "(", "1", "2", ")", "b", ")", "7"])   # source: (a (1 2) b) 7

def parse(tokens):
    """Parse a list of tokens into a list of top-level expressions."""
    tokens = deque(tokens) # add tokens to the que to be processed and becuase its o(1) time complexity becuase a regular pop shifts all item each time 
    program = [] # start the return result 
    while tokens: # while ther are still token to process
        program.append(parse_expr(tokens)) #call this function and pass in the tokens to create the AST
    return program #return the AST

 
#program = []
# current_expr =[[ "a", [ 1, 2 ], "b" ] "7"]
def parse_expr(tokens):
    """Parse ONE expression from the front of tokens and return it."""
    token = tokens.popleft() #pop the fisrt value to chekc if its a open paren a closing or an atom

    if token == "(":
        current_expr = []                                  # open new box when open paren seen
        while tokens and tokens[0] != ")":                 # while tokens and the first token isnt a closing bracket i.e the end of this box 
            current_expr.append(parse_expr(tokens))        # append to the current expression using recursion
        if not tokens:                                      # if we ran out of tokens before the end paren was found , raise a syntax error 
            raise SyntaxError("Unexpected end of input: missing ')' ")
        tokens.popleft()                                   # comsume the ending paren
        return current_expr                                # return the box back 

    elif token == ")":
        raise SyntaxError("Unexpected ')'")             # if ending paren is found without start paren rasie syntax error 

    else:
        return atom(token)                                 # return atom to callers box 

def atom(token):
    """Convert a token to an int if it's a number, otherwise return it as a symbol (str)."""
    try:
        return int(token) #if token cant be changed into an int 
    except ValueError:
        return token # it means its not an int and should be returned as is i.e a string 


if __name__ == "__main__":
    from compiler.tokenizer import tokenize
    print(parse(tokenize("(+ 1 (* 2 3))")))# from collections import deque
    
    

