# OpalF
A module containing Opal1 Functions and a built in Ruby and JS execution functions carrying over variable data.

# How to use
`import opalf`
`jscode = 'console.log("hi");'`
`opalf.js(jscode, globals()) #runs js code`
Output: hi

A similar thing can be done with ruby:
`opalf.ruby()`

Always remember to include globals() when using js() or ruby() unless you don't want variable data to be carried over

And for the opal1 intput() and floatput() functions:
`opalf.intput()`
`opalf.floatput()`

For decant (string decantenation):
`decant(text, piece)`
piece is taken out of text

For typewrite
`typewrite(text,delay)`
prints text like a typewriter, handling the loops and end = "" for you

For cin:
`cin(type, prompt)`
Functions like C++'s std::cin combined with input()

For box()
`box(text, header)`
header + text + (header reversed) will print
ex:
`box("hi","|--)`
Output: --|hi|--

For animate()
pass in any number of frames (2d lists/arrays), and an optional delay= for better control and they will be animated (and cleared after each frame)

For clearlines()
clears the number of lines put in via ANSII escape codes. Used in animate() to clear the frames without wiping the whole terminal.

for loading()
adds 3 types of loading animations: spinner, bar, and loading
it can be used like this: `loading(type="spinner",duration=10)`
Or for a prompt for the spinner: `loading(type="spinner",duration=10,prompt="Loading")`

for html()
`html(file)`
opens a .html file in the browser

for localserver()
`localserver(adress, port, text)`
opens a basic http server that sends a reply when pinged

for ping()
`ping(adress)`
pings an http server for its reply

for timestamp()
`timestamp`
prints the date and time. You can use two of these and do the math if you don't want to use stopwatch()

for stopwatch()
`start = stopwatch()`
`#stuff happens`
`stopwatch(start=start, stop=True)`

start has to be stored in a variable and passed back into the function, but this means you can also set start to whenever you want

for sysinfo()
`sysinfo(display=True)`
Prints general information about the computer, OS, platform, python version, and current directory

cleansplit()
splits by whitespace, perserving that whitespace in itself, along with tabs and newlines. Major for whitespace based parsers


# 📦 File Size
opalf v1.0 is currently 7.52KB
