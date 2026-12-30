# Young Circular Keyboard
# Copyright (c) 2026 Roderick J. Young
# Version 0.9.5.6 — 30 December 2026
# Based on version 0.9.5.4 — 27 December 2026
# Software licensed under MIT.
# The embedded play is separately identified as a literary work.
# The MIT software licence does not grant rights to the play.
# X: https://x.com/RoderickJYoung
# Optional NZ$0.10 Lightning contribution:
# youngcircularkey@stacked.cash
# Payment receiving remains unverified.

MIT_LICENSE = """MIT License

Copyright (c) 2026 Roderick J. Young

Permission is hereby granted, free of charge, to any person
obtaining a copy of this software and associated documentation
files (the "Software"), to deal in the Software without
restriction, including without limitation the rights to use,
copy, modify, merge, publish, distribute, sublicense, and/or
sell copies of the Software, and to permit persons to whom
the Software is furnished to do so, subject to the following
conditions:

The above copyright notice and this permission notice shall
be included in all copies or substantial portions of the
Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY
KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE
WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR
PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS
OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR
OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR
OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE
SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.
"""

PLAY = """MUCH ADO ABOUT A CIRCULAR KEYBOARD

A comedy in five acts, inspired by William Shakespeare,
Christopher Marlowe and the irreverent New Zealand humour
of Billy T. James.

Conceived by Roderick J. Young.
Hamilton, New Zealand, 30 December 2026.

ACT ONE — THE BIRTH OF AN IDEA

Enter Roderick, an inventor, seated before a Raspberry Pi.

RODERICK:
What ancient curse hath laid these letters straight,
In rows devised by men of bygone days?
Why must my fingers wander to and fro,
When nature makes her finest things in circles?
The planets turn, the wheels of fortune spin,
The sun itself presents a rounded face.
Then why, I ask, should letters stand in ranks,
Like soldiers waiting for a war?

Enter the Jester.

JESTER:
Well, mate, probably because nobody thought to ask the keyboard.

RODERICK:
Then I shall build a keyboard of my own!

JESTER:
Good on ya. Does it come with batteries?

ACT TWO — THE TEMPTATION OF THE INVENTOR

Enter Mephistopheles, carrying an iPhone.

MEPHISTOPHELES:
Behold, good Roderick, the knowledge of the world!
Within this glass lies all humanity.
The wisdom of the ancients, every book,
And powers that would make old Faustus weep.

RODERICK:
And can I send a file from here to there?

MEPHISTOPHELES:
Ah. That's a different subscription.

RODERICK:
What devilry is this?
I have constructed something new,
Yet cannot move it from one place to another!

JESTER:
That's progress, mate. In the old days,
we just put it in an envelope.

ACT THREE — THE BATTLE OF TERMINUS

Thunder. A Raspberry Pi glows upon the table.

RODERICK:
Control and X! Release me from this prison!
Let Nano yield and grant me liberty!

NANO:
Save modified buffer?

RODERICK:
Nay!

NANO:
File name to write?

RODERICK:
Confound thee!

Outside, a red motorcar backfires.

JESTER:
Sounds like somebody else's software isn't working either.

Roderick approaches the window, but the motorcar disappears.

RODERICK:
Even the evidence escapes me!

ACT FOUR — THE MERCHANT OF GITHUB

Enter a merchant bearing a magnificent ledger.

MERCHANT:
What price dost thou demand for this invention?

RODERICK:
Ten cents, voluntarily given.
Let those who find assistance in my work
Contribute if they wish, and otherwise
Enjoy the fruits of human ingenuity.

MERCHANT:
And how shall they convey this modest sum?

RODERICK:
By lightning!

Thunder shakes the theatre.

JESTER:
Ten cents? Better hope the thunder doesn't charge a transaction fee.

MERCHANT:
And where shall thy invention be recorded?

RODERICK:
Upon GitHub, that great repository,
Where human knowledge may outlive its maker.

MERCHANT:
Then upload thy file.

A long silence.

RODERICK:
It says download failed.

ACT FIVE — THE TRIUMPH OF THE CIRCLE

Roderick stands before the audience.

RODERICK:
Perhaps the greater lesson lies herein.
We build machines to serve the human mind,
Yet make the mind a servant to machines.
What use is all this computational might,
If ordinary men must struggle so
To carry one small thought from here to there?
Let invention serve humanity,
Not humanity serve invention.
Let letters dance in circles.
Let knowledge travel freely.
Let technology accommodate the person,
Rather than demand the person accommodate technology.

JESTER:
That's all very well, Rod. But have you managed
to upload the bloody thing yet?

RODERICK:
Not yet.

JESTER:
Never mind, mate. At least we've got a play out of it.

The curtain falls. Somewhere in Hamilton,
a red motorcar backfires once more.

FINIS.

Reconstructed from the keyboard development story,
not transcribed from the original radio broadcast.
"""

# Young Circular Keyboard
# Concept: Roderick J. Young
# 30 December 2026
# Version 0.9.5.6

import tkinter as tk
import math
import ctypes as C
import subprocess
import shutil

root = tk.Tk()
root.title("Young Circular Keyboard v0.9.5.6")
root.overrideredirect(True)
root.attributes("-topmost", True)

size = min(520, root.winfo_screenheight()-80,
           root.winfo_screenwidth()-40)

canvas = tk.Canvas(root, bg="#172333",
                   highlightthickness=0,
                   takefocus=0)
canvas.pack(fill="both", expand=True)

upper = False
shapes = []
drag = [0, 0]
xdotool = shutil.which("xdotool")

class Rect(C.Structure):
    _fields_ = [
        ("x", C.c_short),
        ("y", C.c_short),
        ("width", C.c_ushort),
        ("height", C.c_ushort)
    ]

def shape_window():
    try:
        x11 = C.CDLL("libX11.so.6")
        ext = C.CDLL("libXext.so.6")
        x11.XOpenDisplay.argtypes = [C.c_char_p]
        x11.XOpenDisplay.restype = C.c_void_p
        x11.XCloseDisplay.argtypes = [C.c_void_p]
        x11.XSync.argtypes = [C.c_void_p, C.c_int]
        ext.XShapeCombineRectangles.argtypes = [
            C.c_void_p, C.c_ulong,
            C.c_int, C.c_int, C.c_int,
            C.POINTER(Rect), C.c_int,
            C.c_int, C.c_int
        ]
        display = x11.XOpenDisplay(None)
        if not display:
            return
        root.update_idletasks()
        window = root.winfo_id()
        windows = {window, int(root.wm_frame(), 0)}

        x11.XQueryTree.argtypes = [
            C.c_void_p, C.c_ulong,
            C.POINTER(C.c_ulong),
            C.POINTER(C.c_ulong),
            C.POINTER(C.POINTER(C.c_ulong)),
            C.POINTER(C.c_uint)
        ]
        x11.XQueryTree.restype = C.c_int
        x11.XFree.argtypes = [C.c_void_p]

        desktop = C.c_ulong()
        parent = C.c_ulong()
        children = C.POINTER(C.c_ulong)()
        count = C.c_uint()

        if x11.XQueryTree(
            display, window,
            C.byref(desktop),
            C.byref(parent),
            C.byref(children),
            C.byref(count)
        ):
            if parent.value not in (0, desktop.value):
                windows.add(parent.value)
            if children:
                x11.XFree(children)

        windows.discard(desktop.value)
        windows.discard(0)
        rects = (Rect * len(shapes))(*shapes)
        for window in windows:
            ext.XShapeCombineRectangles(
                display, window, 0, 0, 0,
                rects, len(shapes), 0, 0)
        x11.XSync(display, 0)
        x11.XCloseDisplay(display)
    except Exception as error:
        print("Window shaping unavailable:", error)

caps_timer = None
caps_index = 0

caps_colours = [
    "#cd96ff",
    "#8296ff",
    "#46d2ff",
    "#64ff96",
    "#ffff64",
    "#ffb950",
    "#ff6e6e"
]

def paint_caps():
    colour = (
        caps_colours[caps_index]
        if upper else "#f4d8a0"
    )
    canvas.itemconfigure(
        "caps_background",
        fill=colour, outline=colour)

def animate_caps():
    global caps_timer, caps_index
    if not upper:
        caps_timer = None
        paint_caps()
        return

    paint_caps()
    caps_index = (
        caps_index+1
    ) % len(caps_colours)

    caps_timer = root.after(
        500, animate_caps)

def press(key):
    global upper, caps_timer, caps_index

    if key == "Caps Lock":
        upper = not upper

        if caps_timer is not None:
            root.after_cancel(caps_timer)
            caps_timer = None

        if upper:
            caps_index = 0
            animate_caps()
        else:
            paint_caps()
        return

    if not xdotool:
        print("Install xdotool first")
        return

    special = {
        "↑": "Up",
        "↓": "Down",
        "Back": "BackSpace",
        "Space": "space",
        "Return": "Return"
    }

    if key in special:
        subprocess.Popen([
            xdotool, "key", special[key]
        ])
    else:
        if upper and len(key)==1:
            key = key.upper()

        subprocess.Popen([
            xdotool, "type", "--", key
        ])


def resize(amount):
    global size

    old = size
    px = root.winfo_pointerx()
    py = root.winfo_pointery()
    wx = root.winfo_rootx()
    wy = root.winfo_rooty()

    limit = min(root.winfo_screenwidth()-20,
                root.winfo_screenheight()-40)

    size = max(240,min(limit,size+amount))

    if size == old:
        return

    if amount != 0:
        ratio = size/old
        nx = round(px-(px-wx)*ratio)
        ny = round(py-(py-wy)*ratio)

        root.geometry(
            "%dx%d%+d%+d" %
            (size,size,nx,ny))

    draw()


def start_move(event):
    drag[0] = event.x_root-root.winfo_x()
    drag[1] = event.y_root-root.winfo_y()

def move(event):
    x = event.x_root-drag[0]
    y = event.y_root-drag[1]
    root.geometry("+%d+%d" % (x, y))

def key_shape(key, x, y, w, h,
              circular, colour, action):
    tag = "key"+str(len(canvas.find_all()))
    x1, y1 = x-w/2, y-h/2
    x2, y2 = x+w/2, y+h/2

    if circular:
        canvas.create_oval(
            x1, y1, x2, y2,
            fill=colour, outline="#555555",
            tags=tag)
        rx, ry = w/2, h/2
        for yy in range(math.floor(y1),
                        math.ceil(y2)):
            dy = (yy+0.5-y)/ry
            if abs(dy) < 1:
                dx = rx*math.sqrt(1-dy*dy)
                left = math.floor(x-dx)
                right = math.ceil(x+dx)
                shapes.append(Rect(
                    left, yy, right-left, 1))

    elif key.isdigit():
        canvas.create_rectangle(
            x1, y1, x2, y2,
            fill=colour, outline="#555555",
            tags=tag)
        shapes.append(Rect(
            int(x1), int(y1),
            math.ceil(w), math.ceil(h)))

    else:
        r = min(w,h)/2
        canvas.create_rectangle(
            x1+r, y1, x2-r, y2,
            fill=colour, outline=colour,
            tags=tag)
        canvas.create_oval(
            x1, y1, x1+2*r, y2,
            fill=colour, outline=colour,
            tags=tag)
        canvas.create_oval(
            x2-2*r, y1, x2, y2,
            fill=colour, outline=colour,
            tags=tag)

        for yy in range(math.floor(y1),
                        math.ceil(y2)):
            dy = yy+0.5-y
            if abs(dy) < r:
                dx = math.sqrt(r*r-dy*dy)
                left = math.floor(x1+r-dx)
                right = math.ceil(x2-r+dx)
                shapes.append(Rect(
                    left, yy, right-left, 1))

    canvas.create_text(
        x, y, text=key,
        font=("Arial", max(7,int(h*0.62)) if circular and key.isalpha() and len(key)==1 and key.islower() else max(7,int(h*0.40)),
              "bold"),
        fill="#172333", tags=tag)

    if key == "Caps Lock":
        for item in canvas.find_withtag(tag):
            if canvas.type(item) != "text":
                canvas.addtag_withtag(
                    "caps_background", item)
        paint_caps()

    if key in ("↑", "↓"):
        for item in canvas.find_withtag(tag):
            if canvas.type(item) == "text":
                canvas.delete(item)

        direction = -1 if key == "↑" else 1

        points = [
            x, y+direction*h*0.43,
            x-w*0.23, y,
            x-w*0.09, y,
            x-w*0.09, y-direction*h*0.40,
            x+w*0.09, y-direction*h*0.40,
            x+w*0.09, y,
            x+w*0.23, y
        ]

        canvas.create_polygon(
            points, fill="#000000",
            outline="#000000", tags=tag)

    if key == "Move":
        canvas.tag_bind(
            tag, "<ButtonPress-1>", start_move)
        canvas.tag_bind(
            tag, "<B1-Motion>", move)
    else:
        canvas.tag_bind(
            tag, "<Button-1>",
            lambda event: action())


def show_about():
    import webbrowser
    win = tk.Toplevel(root)
    win.title("About — Young Circular Keyboard v0.9.5.6")
    win.geometry("{}x{}".format(
        min(680, root.winfo_screenwidth()-40),
        min(600, root.winfo_screenheight()-80)))
    win.attributes("-topmost", True)

    tk.Label(win, text="Young Circular Keyboard™",
             font=("Arial", 16, "bold")).pack(pady=6)
    tk.Label(win, text="Roderick J. Young — 30 December 2026").pack()
    tk.Label(win, text="Version 0.9.5.6 — MIT software licence").pack()
    tk.Label(win, text="Optional NZ$0.10 Lightning contribution").pack()
    address = "youngcircularkey@stacked.cash"
    tk.Label(win, text=address).pack()

    def copy_address():
        win.clipboard_clear()
        win.clipboard_append(address)
        win.update_idletasks()

    buttons = tk.Frame(win)
    buttons.pack(pady=6)
    tk.Button(buttons, text="Copy payment address",
              command=copy_address).pack(side="left")
    tk.Button(buttons, text="Follow on X",
              command=lambda: webbrowser.open(
                  "https://x.com/RoderickJYoung")).pack(side="left")
    tk.Button(buttons, text="Close",
              command=win.destroy).pack(side="left")

    tk.Label(win, text="Payment receiving test pending.").pack()

    frame = tk.Frame(win)
    frame.pack(fill="both", expand=True, padx=8, pady=8)
    scroll = tk.Scrollbar(frame)
    scroll.pack(side="right", fill="y")
    text = tk.Text(frame, wrap="word", font=("Arial", 12),
                   yscrollcommand=scroll.set)
    text.pack(side="left", fill="both", expand=True)
    scroll.config(command=text.yview)
    text.insert("1.0", PLAY + "\n\nSOFTWARE LICENCE\n\n" + MIT_LICENSE)
    text.config(state="disabled")


def draw():
    canvas.delete("all")
    shapes.clear()
    root.geometry("%dx%d" % (size,size))
    c = size/2

    # Circular alphabet
    radius = size*0.29
    diameter = 2*radius*math.sin(math.pi/26)
    letters = "abcdefghijklmnopqrstuvwxyz"

    for i,key in enumerate(letters):
        a = 2*math.pi*i/26
        key_shape(
            key,
            c+radius*math.sin(a),
            c-radius*math.cos(a),
            diameter, diameter,
            True, "#ffffff",
            lambda k=key: press(k))

    # Blue square numbers
    radius = size*0.36
    side = size*0.065

    for i,key in enumerate("0123456789"):
        positions = [0,2.5,5,8,10.5,
                     13,15.5,18,21.5,23.5]
        a = 2*math.pi*positions[i]/26
        radius = size*(0.355 if i in (1,9)
                       else 0.36)
        key_shape(
            key,
            c+radius*math.sin(a),
            c-radius*math.cos(a),
            side, side,
            False, "#b9d9f5",
            lambda k=key: press(k))

    # Yellow circular punctuation
    symbols = [".",",","?","!","@","-","_"]
    for i,key in enumerate(symbols):
        x = c+(i-3)*size*0.085
        key_shape(
            key,x,size*0.075,
            size*0.065,size*0.065,
            True,"#f4d8a0",
            lambda k=key: press(k))

    # Two red circular close buttons
    for x in (0.15,0.85):
        key_shape(
            "X",size*x,size*0.075,
            size*0.065,size*0.065,
            True,"#ff9999",
            root.destroy)

    # Move and resizing controls
    controls = [
        ("Smaller",0.16,0.285,0.16,
         lambda: resize(-40)),
        ("Larger",0.84,0.285,0.16,
         lambda: resize(40)),
        ("Move",0.345,0.148,0.13,
         lambda: None),
        ("Move",0.83,0.86,0.13,
         lambda: None)
    ]

    for key,x,y,w,action in controls:
        key_shape(
            key,size*x,size*y,
            size*w,size*0.052,
            False,"#a8e6b0",action)

    # Duplicate typing controls
    controls = [
        ("↑",0.19,0.79,0.10),
        ("↓",0.81,0.79,0.10),
        ("Caps Lock",0.2125,0.86,0.175),
        ("Return",0.375,0.86,0.13),
        ("Space",0.68,0.86,0.13),
        ("Back",0.19,0.72,0.13),
        ("Back",0.655,0.148,0.13),
        ("Return",0.81,0.72,0.15),
        ("Return",0.16,0.17,0.15),
        ("Return",0.84,0.17,0.15)
    ]

    for key,x,y,w in controls:
        key_shape(
            key,size*x,size*y,
            size*w,size*0.052,
            False,"#f4d8a0",
            lambda k=key: press(k))

    # About button inside the alphabet circle
    key_shape(
        "About", size*0.50, size*0.50,
        size*0.24, size*0.075,
        False, "#a8e6b0", show_about)

    # Transparent spectrum signature v0.9.5.6
    try:
        from PIL import Image, ImageDraw, ImageFont, ImageTk

        signature = (
            "Young Circular Keyboard™ v0.9.5.6 — "
            "Roderick J. Young — 30 December 2026"
        )

        width = max(1, int(size*0.80))
        fontpath = (
            "/usr/share/fonts/truetype/dejavu/"
            "DejaVuSans-Bold.ttf"
        )

        fs = max(6, int(size*0.045))
        font = ImageFont.truetype(fontpath, fs)

        while font.getsize(signature)[0] > width and fs > 5:
            fs -= 1
            font = ImageFont.truetype(fontpath, fs)

        bounds = (0,0,*font.getsize(signature))
        height = bounds[3] - bounds[1] + 2

        img = Image.new(
            "RGBA", (width, height), (0,0,0,0))
        draw = ImageDraw.Draw(img)

        colours = [
            (205,150,255),
            (130,150,255),
            (70,210,255),
            (100,255,150),
            (255,255,100),
            (255,185,80),
            (255,110,110)
        ]

        xpos = (width-font.getsize(signature)[0])/2

        for i,ch in enumerate(signature):
            p = i/max(1,len(signature)-1)
            q = p*(len(colours)-1)
            j = min(int(q),len(colours)-2)
            f = q-j

            rgb = tuple(
                int(colours[j][k]*(1-f)
                    + colours[j+1][k]*f)
                for k in range(3)
            )

            draw.text(
                (xpos,1-bounds[1]),
                ch,font=font,fill=rgb+(255,))
            xpos += font.getsize(ch)[0]

        left = int(size*0.10)
        top = max(0,int(size*0.041)-height)

        # Shape the window around visible letter pixels
        alpha = img.getchannel("A")
        letter_shapes = []

        for yy in range(height):
            xx = 0
            while xx < width:
                if alpha.getpixel((xx,yy)) >= 100:
                    begin = xx
                    while (
                        xx < width and
                        alpha.getpixel((xx,yy)) >= 100
                    ):
                        xx += 1

                    letter_shapes.append(
                        Rect(left+begin,top+yy,
                             xx-begin,1))
                else:
                    xx += 1

        canvas.signature_image = ImageTk.PhotoImage(img)

        canvas.create_image(
            left,top,
            image=canvas.signature_image,
            anchor="nw")

        shapes.extend(letter_shapes)

    except Exception as error:
        print("Signature refinement:",error)

    # Preserve original keyboard transparency
    root.after_idle(shape_window)
    root.after(200,shape_window)

root.geometry("+100+50")
root.after(100, draw)
root.mainloop()
