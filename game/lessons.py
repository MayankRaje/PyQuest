from dataclasses import dataclass
import ast
from engine import run, ChallengeError

@dataclass(frozen=True)
class Lesson:
    title:str
    concept:str
    story:str
    analogy:str
    starter:str
    solution:str
    expected:tuple
    hints:tuple
    choices:tuple
    required:type

LESSONS=(
 Lesson("Wake Pip", "Print", "Make Pip the robot say Hello!", "print is like a loudspeaker for your computer.",
        'print("Hi")','print("Hello")',("Hello",),("Change the word inside the quotes.","Use print with the exact word Hello."),('"Hello"','"Bye"','"Hi"'),ast.Call),
 Lesson("Pack treasure", "Variables", "Put 5 gems in a named box, then show the number.", "A variable is a box with a name tag.",
        'gems = 2\nprint(gems)','gems = 5\nprint(gems)',("5",),("Change the value stored in gems.","Keep print(gems) so the box is opened."),("2","5","8"),ast.Assign),
 Lesson("Magic gate", "Conditions", "Pip has a key. Make the gate say Open.", "If it rains, take an umbrella. Otherwise, don't.",
        'has_key = False\nif has_key:\n    print("Open")\nelse:\n    print("Closed")','has_key = True\nif has_key:\n    print("Open")\nelse:\n    print("Closed")',("Open",),("True means Pip has the key.","The if block runs when has_key is True."),("True","False","0"),ast.If),
 Lesson("Jump the river", "Loops", "Make Pip jump exactly three times.", "A loop is like clapping three times.",
        'for i in range(1):\n    print("Jump")','for i in range(3):\n    print("Jump")',("Jump","Jump","Jump"),("range tells Python how many repeats.","Replace 1 with 3. Keep the indented print."),("1","3","5"),ast.For),
 Lesson("Bug detective", "Debugging", "Fix the broken message so Pip says Ready!", "Debugging is finding and fixing a mistake in a puzzle.",
        'prnt("Ready")','print("Ready")',("Ready",),("Look closely at the command name.","The word print is missing an i."),("prnt","print","Print"),ast.Call),
)
def choice_code(index, choice):
    l=LESSONS[index]
    old=('"Hi"','2','False','1','prnt')[index]
    return l.starter.replace(old,choice,1)

def check(index, source):
    l=LESSONS[index]
    try:
        out,env=run(source)
        tree=ast.parse(source)
        if tuple(out)!=l.expected:
            return False, "Not quite. Look at Pip's output and try again.",out
        if not any(isinstance(n,l.required) for n in ast.walk(tree)):
            return False,"Try using the mission's new concept.",out
        if index==1 and (env.get("gems")!=5 or not any(isinstance(n,ast.Call) and n.args and isinstance(n.args[0],ast.Name) and n.args[0].id=="gems" for n in ast.walk(tree))):
            return False,"Store 5 in gems, then print(gems).",out
        if index==2:
            # Check that the gate really responds to the key, not just a hardcoded message.
            lines=source.splitlines()
            alternate=None
            for i,line in enumerate(lines):
                if line.strip()=="has_key = True":
                    lines[i]=line.replace("True","False")
                    alternate="\n".join(lines)
                    break
            if alternate is None or run(alternate)[0]!=["Closed"]:
                return False,"Make the gate work both with and without the key.",out
        if index==3 and not any(isinstance(n,ast.For) and any(isinstance(m,ast.Call) and isinstance(m.func,ast.Name) and m.func.id=="print" for m in ast.walk(n)) for n in ast.walk(tree)):
            return False,"Put print inside the loop.",out
        return True,"Wonderful! You solved the mission!",out
    except ChallengeError as e:
        return False,str(e),[]
