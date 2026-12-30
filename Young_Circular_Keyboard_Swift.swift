// Young Circular Keyboard — Swift milestone 1.0
// Concept and copyright © 2026 Roderick J. Young, Hamilton, New Zealand.
// 31 December 2026. Developed with ChatGPT.
//
// REM — FROM THE SPOKEN WORD TO THE CIRCULAR KEYBOARD
// A historical and autobiographical note for future readers.
//
// Long before computer languages, Socrates explored ideas by questioning.
// Plato recorded philosophical dialogues in which Socrates is often the
// principal speaker. Aristotle developed a systematic account of deductive
// logic, including the syllogism. These are intellectual antecedents to
// formalizing reasoning, not a direct genealogy of computer programming.
//
// The human pursuit of pattern also took a mechanical path. The Jacquard
// loom demonstrated in 1801 used chains of punched cards to control woven
// patterns. The Analytical Engine proposed by Charles Babbage in the 1830s
// envisaged card-based instructions; Ada Lovelace explored the wider
// possibilities of the machine in her 1843 notes. Herman Hollerith used
// punched cards to process data for the 1890 United States census.
// What began as a pattern in fabric became, in another setting, a way of
// encoding information and instructions. Electronic computing, keyboards,
// programming languages, graphical interfaces and digital audio followed.
//
// In the author's own recalled experience, analogue-to-digital studio work
// in Southland in the Windows 95 era involved a commercial CD project,
// Cuts Deeper Than a Knife, performed by Maire Hazelmore (recalled spelling).
// The precise title, credits and historical priority await archival checking.
// That personal experience forms part of the context of this 2026 project,
// whose earlier milestones include DOS-style experiments, Python, HTML
// and C++. The present Swift version is not a claim of a 1990s Swift program.
//
// Chris Lattner began developing Swift in July 2010. Apple introduced it in
// 2014 and released its open-source project on 3 December 2015. Swift
// brings together ideas from many earlier languages and aims to make
// programming safer and more approachable.
//
// The Young Circular Keyboard explores a different way to arrange symbols,
// using a radius and angular position. The spherical transform included here
// is an invitation to further mathematical and interface experimentation.
// Spoken language comes full circle through the native read-aloud function.
// No original recordings are bundled: this keeps the source lightweight
// and leaves authorized audio integration to future contributors.
//
// The project is also a historical record of experimentation. Readers are
// invited to explore earlier versions, identify limitations, and discover
// small intellectual Easter eggs. Earlier milestones and their imperfections
// should remain visible. The software is a prototype, not a finished product.
//
// Historical reading:
// Stanford Encyclopedia of Philosophy, Ancient Logic:
//   https://plato.stanford.edu/entries/logic-ancient/
// Computer History Museum, Punched Cards Control Jacquard Loom:
//   https://www.computerhistory.org/storageengine/punched-cards-control-jacquard-loom/
// Chris Lattner, personal account of Swift's development:
//   https://www.chrislattner.com/
// Apple, Swift released as open source (3 December 2015):
//   https://www.apple.com/newsroom/2015/12/03Apple-Releases-Swift-as-Open-Source/
// Swift.org, About Swift:
//   https://www.swift.org/about/
//
// Native macOS prototype, designed for macOS 10.15 and later.
// Build on a Mac with Xcode Command Line Tools:
//   swiftc Young_Circular_Keyboard_Swift.swift -o young-swift
//   ./young-swift
// This program edits its own text area, not other applications.
// MIT licence: permission is granted, free of charge, to any person obtaining
// a copy of this software and associated documentation files (the "Software"),
// to deal in the Software without restriction, including without limitation
// the rights to use, copy, modify, merge, publish, distribute, sublicense,
// and/or sell copies of the Software, and to permit persons to whom the
// Software is furnished to do so, subject to the following conditions:
// The above copyright notice and this permission notice shall be included in
// all copies or substantial portions of the Software.
// THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
// IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
// FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL
// THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
// LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING
// FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS
// IN THE SOFTWARE.

import AppKit

struct CircularGeometry {
    static func point(radius: CGFloat, index: Int, count: Int, side: CGFloat) -> CGPoint {
        let angle = 2 * CGFloat.pi * CGFloat(index) / CGFloat(count)
        return CGPoint(x: side * (0.5 + radius * sin(angle)),
                       y: side * (0.5 - radius * cos(angle)))
    }

    static func spherical(radius: Double, azimuth: Double, colatitude: Double)
        -> (x: Double, y: Double, z: Double) {
        return (radius * sin(colatitude) * sin(azimuth),
                -radius * sin(colatitude) * cos(azimuth),
                radius * cos(colatitude))
    }
}

final class KeyboardView: NSView {
    override var isFlipped: Bool { true }
    let letters = Array("abcdefghijklmnopqrstuvwxyz").map(String.init)
    let outer = Array("0123456789.,?!@-_").map(String.init)
    var letterButtons = [NSButton]()
    var outerButtons = [NSButton]()
    var controls = [NSButton]()
    var onKey: ((String) -> Void)?
    private var caps = false

    override init(frame frameRect: NSRect) {
        super.init(frame: frameRect)
        for (i, letter) in letters.enumerated() {
            letterButtons.append(addKey(letter, tag: i))
        }
        for (i, symbol) in outer.enumerated() {
            outerButtons.append(addKey(symbol, tag: 100 + i))
        }
        for (i, name) in ["Return", "Back", "Space", "Caps"].enumerated() {
            controls.append(addKey(name, tag: 200 + i))
        }
    }

    required init?(coder: NSCoder) { fatalError("Use init(frame:)") }

    private func addKey(_ label: String, tag: Int) -> NSButton {
        let button = NSButton(title: label, target: self, action: #selector(pressed(_:)))
        button.bezelStyle = .rounded
        button.tag = tag
        addSubview(button)
        return button
    }

    @objc private func pressed(_ sender: NSButton) {
        let id = sender.tag
        if id < 100 {
            let letter = letters[id]
            onKey?(caps ? letter.uppercased() : letter)
        } else if id < 200 {
            onKey?(outer[id - 100])
        } else {
            switch id {
            case 200: onKey?("\n")
            case 201: onKey?("BACK")
            case 202: onKey?(" ")
            case 203:
                caps.toggle()
                sender.title = caps ? "CAPS" : "Caps"
                for (i, b) in letterButtons.enumerated() {
                    b.title = caps ? letters[i].uppercased() : letters[i]
                }
            default: break
            }
        }
    }

    override func layout() {
        super.layout()
        let side = min(bounds.width, bounds.height)
        let offset = CGPoint(x: (bounds.width - side) / 2,
                             y: (bounds.height - side) / 2)
        func place(_ b: NSButton, at p: CGPoint, w: CGFloat, h: CGFloat) {
            b.frame = NSRect(x: offset.x + p.x - w/2, y: offset.y + p.y - h/2,
                             width: w, height: h)
            b.font = .systemFont(ofSize: max(9, min(16, h * 0.42)), weight: .medium)
        }
        for (i, b) in letterButtons.enumerated() {
            place(b, at: CircularGeometry.point(radius: 0.32, index: i,
                count: letters.count, side: side), w: side*0.054, h: side*0.054)
        }
        for (i, b) in outerButtons.enumerated() {
            place(b, at: CircularGeometry.point(radius: 0.44, index: i,
                count: outer.count, side: side), w: side*0.077, h: side*0.077)
        }
        place(controls[0], at: CGPoint(x: side*0.5, y: side*0.5), w: side*0.21, h: side*0.09)
        place(controls[1], at: CGPoint(x: side*0.38, y: side*0.62), w: side*0.19, h: side*0.08)
        place(controls[2], at: CGPoint(x: side*0.62, y: side*0.62), w: side*0.19, h: side*0.08)
        place(controls[3], at: CGPoint(x: side*0.5, y: side*0.38), w: side*0.19, h: side*0.08)
    }

    override func draw(_ dirtyRect: NSRect) {
        super.draw(dirtyRect)
        let side = min(bounds.width, bounds.height)
        let center = CGPoint(x: bounds.midX, y: bounds.midY)
        NSColor.controlBackgroundColor.setFill()
        NSBezierPath(ovalIn: NSRect(x: center.x-side*0.49, y: center.y-side*0.49,
                                   width: side*0.98, height: side*0.98)).fill()
        NSColor.separatorColor.setStroke()
        for radius in [CGFloat(0.32), CGFloat(0.44)] {
            let path = NSBezierPath(ovalIn: NSRect(x: center.x-side*radius,
                              y: center.y-side*radius, width: 2*side*radius, height: 2*side*radius))
            path.lineWidth = 1
            path.stroke()
        }
    }
}

final class MainView: NSView {
    override var isFlipped: Bool { true }
    private let title = NSTextField(labelWithString: "Young Circular Keyboard")
    private let credit = NSTextField(labelWithString: "Swift · Roderick J. Young · 31 December 2026")
    private let scroll = NSScrollView()
    private let editor = NSTextView()
    private let board = KeyboardView(frame: .zero)
    private let speak = NSButton(title: "Read aloud", target: nil, action: nil)
    private let stop = NSButton(title: "Stop audio", target: nil, action: nil)
    private let synth = NSSpeechSynthesizer()

    override init(frame frameRect: NSRect) {
        super.init(frame: frameRect)
        title.font = .systemFont(ofSize: 23, weight: .semibold)
        credit.font = .systemFont(ofSize: 12)
        editor.font = .systemFont(ofSize: 18)
        editor.isRichText = false
        editor.isVerticallyResizable = true
        editor.isHorizontallyResizable = false
        editor.autoresizingMask = [.width]
        editor.textContainer?.widthTracksTextView = true
        editor.textContainer?.containerSize = NSSize(width: 1, height: CGFloat.greatestFiniteMagnitude)
        editor.textContainerInset = NSSize(width: 8, height: 8)
        scroll.hasVerticalScroller = true
        scroll.borderType = .bezelBorder
        scroll.documentView = editor
        speak.target = self
        speak.action = #selector(readAloud)
        stop.target = self
        stop.action = #selector(stopAudio)
        board.onKey = { [weak self] key in self?.typeKey(key) }
        for view in [title, credit, scroll, board, speak, stop] as [NSView] { addSubview(view) }
    }

    required init?(coder: NSCoder) { fatalError("Use init(frame:)") }

    override func layout() {
        super.layout()
        let w = bounds.width, h = bounds.height
        title.frame = NSRect(x: 16, y: 12, width: w - 32, height: 29)
        credit.frame = NSRect(x: 16, y: 44, width: w - 32, height: 19)
        scroll.frame = NSRect(x: 16, y: 73, width: w - 32, height: 116)
        editor.frame.size.width = scroll.contentSize.width
        // The board is a separate contained view; no key can enter the text box.
        board.frame = NSRect(x: 12, y: 200, width: w - 24, height: max(0, h - 252))
        board.needsLayout = true
        board.needsDisplay = true
        speak.frame = NSRect(x: 16, y: h - 43, width: 120, height: 30)
        stop.frame = NSRect(x: 146, y: h - 43, width: 112, height: 30)
    }

    private func typeKey(_ key: String) {
        if key == "BACK" {
            editor.deleteBackward(nil)
        } else {
            editor.insertText(key, replacementRange: editor.selectedRange())
        }
        window?.makeFirstResponder(editor)
    }

    @objc private func readAloud() {
        synth.stopSpeaking()
        if !editor.string.trimmingCharacters(in: .whitespacesAndNewlines).isEmpty {
            synth.startSpeaking(editor.string)
        }
    }
    @objc private func stopAudio() { synth.stopSpeaking() }
}

final class AppDelegate: NSObject, NSApplicationDelegate {
    private var window: NSWindow?
    func applicationDidFinishLaunching(_ notification: Notification) {
        let w = NSWindow(contentRect: NSRect(x: 0, y: 0, width: 630, height: 800),
                         styleMask: [.titled, .closable, .miniaturizable, .resizable],
                         backing: .buffered, defer: false)
        w.title = "Young Circular Keyboard — Swift"
        w.contentMinSize = NSSize(width: 500, height: 710)
        w.contentView = MainView(frame: w.contentRect(forFrameRect: w.frame))
        w.center()
        w.makeKeyAndOrderFront(nil)
        window = w
        NSApp.activate(ignoringOtherApps: true)
    }
    func applicationShouldTerminateAfterLastWindowClosed(_ sender: NSApplication) -> Bool { true }
}

let app = NSApplication.shared
let delegate = AppDelegate()
app.delegate = delegate
app.setActivationPolicy(.regular)
app.run()
