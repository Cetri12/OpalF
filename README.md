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

For cin:
`cin(type, prompt)`
Functions like C++'s std::cin combined with input()

For box()
`box(text, header)`
header + text + (header reversed) will print
ex:
`box("hi","|--)`
Output: --|hi|--

# 📦 File Size
opalf v1.0 is currently 4KB
