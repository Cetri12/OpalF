#OpalF utility functions Module
#Made 12/26/2026 as a utility library for future projects

import subprocess
from pathlib import Path
import builtins
import os
import time

#intput()
def intput(prompt=""):
    return int(input(prompt))

#floatput()
def floatput(prompt=""):
    return float(input(prompt))

#decant()
def decant(Host, Subt):
    if isinstance(Host, str) and isinstance(Subt, str):
        if Host.endswith(Subt):
            SPOS = Host.rfind(Subt)
            Host = list(Host)
            del Host[SPOS:len(Host)]
            return "".join(Host)
        else:
            return Host
    else:
        return Host

#cin()
def cin(itype, prompt=""):
    text = input(prompt)
    retdata = []
    numbers = "0123456789"
    floats = "0123456789."
    if itype == "int" and isinstance(itype, int):
        for i in text:
            if i in numbers:
                retdata.append(i)
            else:
                return "".join(retdata)
        return "".join(retdata)

    elif (itype == "char" or itype == "chr") and isinstance(itype, str):
        return text[0]

    elif itype == "float" and isinstance(itype, float):
        decp = False
        for i in text:
            if i == "." and decp == False:
                decp = True

            if i == "." and decp == True:
                return "".join(retdata)

            if i in floats:
                retdata.append(i)
            else:
                return "".join(retdata)
        return "".join(retdata)
    return None

#Js runner
def js(code, scope=None):
    #Converting Python Vars to JS format and injecting them
    if scope != None:
        jsvars = []
        for name in scope:
            if name.startswith("_"):
                continue

            val = scope[name]
            t = type(val).__name__


            #Sorting out formatting variables
            t = builtins.type(val)
            if t == int or t == float:
                jsvars.append("let " + name + " = " + str(val) + ";")
            elif t == str:
                jsvars.append("let " + name + ' = "' + val + '";')
            elif t == bool:
                jsvars.append("let " + name + " = " + ("true" if val else "false") + ";")

    #running the code
    jspath = Path(__file__).parent / "Opalf.js"
    with open(jspath, "w") as jscode:
        jscode.write("\n".join(jsvars) + "\n" + code)
    subprocess.run(["node", jspath])
    os.remove(jspath)

#Ruby runner
def ruby(code, scope=None):
    #Converting Python Vars to ruby format and injecting them
    if scope != None:
        rbvars = []
        for name in scope:
            if name.startswith("_"):
                continue

            val = scope[name]
            t = type(val).__name__

            #Sorting out formatting variables
            t = builtins.type(val)
            if t == int or t == float:
                rbvars.append( name + " = " + str(val))
            elif t == str:
                rbvars.append(name + ' = "' + val + '"')
            elif t == bool:
                rbvars.append(name + " = " + ("true" if val else "false"))

    #running the code
    rbpath = Path(__file__).parent / "Opalf.rb"
    with open(rbpath, "w") as rbcode:
        rbcode.write("\n".join(rbvars) + "\n" + code)
    subprocess.run(["ruby", rbpath])
    os.remove(rbpath)

#typewrite()
def typewrite(text, delay):
    for i in list(text):
        print(i, end="")
        time.sleep(delay)

#clear()
def clear():
    if os.name == "nt":
        os.system('cls')
    else:
        os.system('clear')

#box()
def box(text, header):
    print(header + text + header[::-1])

#clearlines()
def clearlines(lnum):
    for i in range(lnum):
        print("\x1b[1A\x1b[2K", end="")

#animate()
def animate(*frames, delay=0.1):
    for i in frames:
        lines = 0
        for rows in i:
            print("".join(rows))
            lines += 1
        time.sleep(delay)
        clearlines(lines)
