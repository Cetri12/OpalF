#OpalF utility functions Module
#Made 12/26/2026 as a utility library for future projects

import subprocess
from pathlib import Path
import builtins
import os
import time
import random
import webbrowser
from http.server import HTTPServer, SimpleHTTPRequestHandler #For http 🥀
from http.server import HTTPServer, BaseHTTPRequestHandler #Also for http 🥀🥀
import urllib.request
from datetime import datetime
import platform
import re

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
        print("\r\x1b[1A\x1b[2K", end="")

#animate()
def animate(*frames, delay=0.1):
    for i in frames:
        lines = 0
        for rows in i:
            print("".join(rows))
            lines += 1
        time.sleep(delay)
        clearlines(lines)

#loading()
def loading(type="spinner", duration=1, prompt=""):
    duration = int(duration)
    spinframes = ["\\","|", "/","-"]
    loadingframes = ["loading", ".", ".", "."]
    bar = ["[..........]", "[#.........]", "[##........]", "[###.......]", "[####......]", "[#####.....]", "[######....]", "[#######...]", "[########..]", "[#########.]", "[##########]" ]

    if type == "spinner":
        for i in range(duration):
            for j in spinframes:
                print(prompt, j)
                time.sleep(0.1)
                clearlines(1)

    if type == "loading":
        for i in range(duration):
            for j in loadingframes:
                print(j, end="")
                time.sleep(0.5)
            clearlines(1)  
        clearlines(1) 

    if type == "bar":
        for i in range(duration):
            for j in bar:
                print(j, flush=True)
                time.sleep(0.5)
                clearlines(1)
        clearlines(1)

#Color()
def color(text, color):
    if color == "red":
        anscolor = "\033[31m"
    elif color == "green":
        anscolor = "\033[32m"
    elif color == "blue":
        anscolor = "\033[34m"
    elif color == "cyan":
        anscolor = "\033[36m"
    elif color == "magenta":
        anscolor = "\033[35m"
    else: 
        anscolor = "\033[37m"

    return anscolor + text + "\x1b[0m"

#html(). opens a .html file
def html(filename):
    filename = Path(filename).resolve().as_uri()
    webbrowser.open_new(filename)

#A basic http server returning confirmation but doing nothing
def localserver(message, adress="127.0.0.1", port=8000):

    class SimpleHandler(BaseHTTPRequestHandler):
        def do_GET(self):
            self.send_response(200)
            self.send_header("Content-type", "text/plain")
            self.end_headers()
            self.wfile.write(message)

    server = HTTPServer((adress, port), BaseHTTPRequestHandler)
    print(f"Server running at http://{adress}:{port}")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nStopping server...")
    finally:
        server.server_close()
        print("Port closed.")

#Pings an http server
def ping(adress):
    response = urllib.request.urlopen(adress)
    text = response.read().decode("utf-8")
    print(f"Reply from {adress}:", text)

#prints date and time
def timestamp():
    time = datetime.now()
    print(time)

#stopwatch
def stopwatch(start="", end="", stop=False):
    if not stop:
        start = datetime.now()
        return start
    else:
        end = datetime.now()
        elapsed = end - start
        print(f"Time Elapsed: {elapsed}")
        return end
    return elapsed

#sysinfo
def sysinfo(display=True):
    info = []
    info.append("OS: " + platform.system())
    info.append("OS version: " + platform.release())
    info.append("Architecture: " + platform.machine())
    info.append("Current Working Directory: "+ os.getcwd())
    info.append("Python version: " + platform.python_version())
    info.append("CPU cores: " + str(os.cpu_count()))
    
    if display:
        print("\n".join(info))
    else:
        return info

#revoloutionary for stryx
def cleansplit(text):
    return re.split(r'( )', text)