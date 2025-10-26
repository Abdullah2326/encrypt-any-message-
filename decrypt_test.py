num1 = int(input("enter keys real part : "))
num2 = int(input("enter keys imaginary part : "))

A = complex(3)
B = complex(5)
C = complex(9)
D = complex(11)
E = complex(14)
F = complex(16)
G = complex(18)
H = complex(21)
I = complex(23)
J = complex(25)
K = complex(27)
L = complex(29)
M = complex(30)
N = complex(31)
O = complex(32)
P = complex(34)
Q = complex(36)
R = complex(39)
S = complex(40)
T = complex(41)
U = complex(43)
V = complex(44)
W = complex(46)
X = complex(47)
Y = complex(49)
Z = complex(50)


a = complex(87)
b = complex(13)
c = complex(72)
d = complex(4)
e = complex(59)
f = complex(91)
g = complex(33)
h = complex(2)
i = complex(78)
j = complex(45)
k = complex(10)
l = complex(99)
m = complex(24)
n = complex(67)
o = complex(8)
p = complex(56)
q = complex(1)
r = complex(38)
s = complex(94)
t = complex(81)
u = complex(22)
v = complex(48)
w = complex(15)
x = complex(66)
y = complex(37)
z = complex(19)


tilde = complex(101)
exclamation = complex(102)
at = complex(103)
hash_symbol = complex(104)
dollar = complex(105)
percent = complex(106)
caret = complex(107)
ampersand = complex(108)
asterisk = complex(109)
left_paren = complex(110)
right_paren = complex(111)
underscore = complex(112)
plus = complex(113)
hyphen = complex(114)
equals = complex(115)
left_brace = complex(116)
right_brace = complex(117)
left_bracket = complex(118)
right_bracket = complex(119)
pipe_symbol = complex(120)
backslash = complex(121)
colon = complex(122)
semicolon = complex(123)
quote = complex(124)
apostrophe = complex(125)
less_than = complex(126)
greater_than = complex(127)
comma = complex(128)
period = complex(129)
question_mark = complex(130)
forward_slash = complex(131)
backtick = complex(132)
space = complex(133)


zero = complex(42)
one = complex(12)
two = complex(18)
three = complex(63)
four = complex(20)
five = complex(7)
six = complex(35)
seven = complex(17)
eight = complex(90)
nine = complex(26)

letters = {
    "A": A,
    "B": B,
    "C": C,
    "D": D,
    "E": E,
    "F": F,
    "G": G,
    "H": H,
    "I": I,
    "J": J,
    "K": K,
    "L": L,
    "M": M,
    "N": N,
    "O": O,
    "P": P,
    "Q": Q,
    "R": R,
    "S": S,
    "T": T,
    "U": U,
    "V": V,
    "W": W,
    "X": X,
    "Y": Y,
    "Z": Z,
    "a": a,
    "b": b,
    "c": c,
    "d": d,
    "e": e,
    "f": f,
    "g": g,
    "h": h,
    "i": i,
    "j": j,
    "k": k,
    "l": l,
    "m": m,
    "n": n, 
    "o": o,
    "p": p,
    "q": q,
    "r": r,
    "s": s, 
    "t": t, 
    "u": u, 
    "v": v, 
    "w": w, 
    "x": x,
    "y": y, 
    "z": z, 
    " ": space,
    "~": tilde,
    "!": exclamation,
    "@": at,
    "#": hash_symbol, 
    "$": dollar,
    "%": percent, 
    "^": caret, 
    "&": ampersand, 
    "*": asterisk, 
    "(": left_paren,
    ")": right_paren, 
    "_": underscore, 
    "+": plus, 
    "-": hyphen, 
    "=": equals,
    "{": left_brace, 
    "}": right_brace, 
    "[": left_bracket, 
    "]": right_bracket,
    "|": pipe_symbol, 
    "\\": backslash, 
    ":": colon, 
    ";": semicolon, 
    '"': quote,
    "'": apostrophe, 
    "<": less_than, 
    ">": greater_than, 
    ",": comma, 
    ".": period,
    "?": question_mark, 
    "/": forward_slash, 
    "`": backtick, 
    " ": space,
    "0": zero , 
    "1": one, 
    "2": two, 
    "3": three, 
    "4": four,
    "5": five, 
    "6": six, 
    "7": seven, 
    "8": eight, 
    "9": nine
    }

key = complex(num1, num2)

def decrypt(cipher):
    decrypted = ""
    for item in cipher:
        if isinstance(item, complex):
            value = item / key
            found = False
            for char, num in letters.items():
                if abs(num - value) < 1e-6:
                    decrypted += char
                    found = True
                    break
            if not found:
                decrypted += "?"  
        else:
            decrypted += str(item)
    return decrypted


if __name__ == "__main__":
    
    raw = input("\nPaste cipher code:\n")
    parts = raw.strip().split()
    cipher_list = []
    for p in parts:
        try:
            cipher_list.append(complex(p))
        except:
            cipher_list.append(p)
    plain = decrypt(cipher_list)
    print("\nDecrypted text is :", plain)
