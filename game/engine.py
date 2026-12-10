"""A deliberately tiny Python interpreter. Never executes arbitrary Python."""
import ast

class ChallengeError(ValueError):
    pass

def run(source):
    if len(source) > 2400:
        raise ChallengeError("Try a shorter program.")
    try:
        tree = ast.parse(source)
    except (SyntaxError, ValueError, RecursionError) as exc:
        raise ChallengeError("Check spelling, quotes, colons and indentation.") from exc
    if sum(1 for _ in ast.walk(tree)) > 180:
        raise ChallengeError("Your program is too big for this mission.")
    env, output = {}, []
    budget = 300
    def tick():
        nonlocal budget
        budget -= 1
        if budget < 0:
            raise ChallengeError("Too many steps. Try a smaller loop.")
    def val(n):
        tick()
        if isinstance(n, ast.Constant) and type(n.value) in (str, int, bool):
            if isinstance(n.value, str) and len(n.value) > 120:
                raise ChallengeError("Keep messages short.")
            if type(n.value) is int and abs(n.value) > 1000:
                raise ChallengeError("Use smaller numbers.")
            return n.value
        if isinstance(n, ast.Name) and n.id in env:
            return env[n.id]
        if isinstance(n, ast.Compare) and len(n.ops)==1 and isinstance(n.ops[0], ast.Eq):
            return val(n.left) == val(n.comparators[0])
        raise ChallengeError("This mission uses simple values, names and ==.")
    def name(n):
        if not isinstance(n, ast.Name) or n.id.startswith("_") or n.id in ("print","range"):
            raise ChallengeError("Choose a simple variable name.")
        return n.id
    def block(nodes):
        for n in nodes:
            tick()
            if isinstance(n, ast.Assign) and len(n.targets)==1:
                env[name(n.targets[0])] = val(n.value)
            elif isinstance(n, ast.Expr) and isinstance(n.value, ast.Call):
                c=n.value
                if not isinstance(c.func, ast.Name) or c.func.id!="print" or c.keywords or len(c.args)!=1:
                    raise ChallengeError("Only print(value) is supported here.")
                output.append(str(val(c.args[0])))
                if len(output)>30:
                    raise ChallengeError("Too many messages!")
            elif isinstance(n, ast.If):
                block(n.body if val(n.test) else n.orelse)
            elif isinstance(n, ast.For):
                c=n.iter
                if not isinstance(c, ast.Call) or not isinstance(c.func,ast.Name) or c.func.id!="range" or len(c.args)!=1 or c.keywords or n.orelse:
                    raise ChallengeError("Use a loop like for i in range(3):")
                count=val(c.args[0])
                if type(count) is not int or not 0<=count<=20:
                    raise ChallengeError("Choose a repeat count from 0 to 20.")
                key=name(n.target)
                for i in range(count):
                    tick()
                    env[key]=i
                    block(n.body)
            else:
                raise ChallengeError("That instruction isn't part of this coding playground.")
    # Reject unsupported nodes even in branches that are never executed.
    allowed=(ast.Module,ast.Assign,ast.Name,ast.Load,ast.Store,ast.Constant,ast.Expr,
             ast.Call,ast.If,ast.Compare,ast.Eq,ast.For)
    if any(not isinstance(n,allowed) for n in ast.walk(tree)):
        raise ChallengeError("That instruction isn't supported in this playground.")
    block(tree.body)
    return output, env
