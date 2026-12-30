# Young Circular Keyboard — The Dewdrop, the Circle and the Age of AI
**Roderick J. Young · Hamilton, New Zealand · 31 December 2026**  
C# milestone 1.0 · Concept and copyright © 2026 Roderick J. Young · Developed with ChatGPT

## The dewdrop in the Academy

Imagine a morning in ancient Athens. A bead of dew rests upon a blade of grass. Socrates, Plato and Aristotle are present together — a deliberate impossibility of historical chronology, made possible in this little philosophical fable. As they turn towards the glistening bead, it expands and becomes a 2026 Lenovo laptop.

Socrates asks: “Does this machine know, or does it merely answer?”

Plato wonders whether its luminous images are shadows on a new kind of cave wall, and whether the circle before him is a representation of a more perfect idea.

Aristotle examines the machine, classifies its component parts and asks how its causes and rules produce the movement of a letter across the screen.

These are original imagined lines, not historical quotations. The juxtaposition is the point: the ancients possessed sophisticated reasoning and geometry, but not the chain of precision manufacturing, semiconductor physics, electrical power, display technology and software that allows a computer to respond to a touch. Mechanical devices did exist in antiquity; the missing link was not an inability to imagine or make any gears, but the extraordinary scale and precision needed for modern programmable computation.

## From the cog to the transparent circle

In 1801, Jacquard's loom demonstrated the use of perforated cards to control complex patterns. Babbage's nineteenth-century Analytical Engine proposed using punched cards to instruct an elaborate mechanical computer; its complete design was never realised in his lifetime. Hollerith's 1890 census work brought punched-card processing to a new scale.

Electronic computers, the physical keyboard, pointing devices including the mouse, graphical interfaces and colour displays all made new forms of human expression possible. Early PCs and DOS could draw geometric forms, although the practical constraints on memory, graphics, interaction and sound were much greater. Nothing about the basic circle is intrinsically exclusive to 2026.

In 1997, I recall working with Windows 95 and analogue-to-digital audio equipment during a Southland recording project, associated with Maire Hazelmore and *Cuts Deeper Than a Knife*. I recall it as Southland's first locally produced CD; the spelling, credits and historical priority await archival confirmation. It helped shape my interest in bringing sound and computation together.

In December 2026 the Young Circular Keyboard was developed experimentally using Python/Tkinter on Raspberry Pi hardware. In the Python v0.9.5.4 source, the transparent spectrum signature is explicitly identified, as is preservation of the original keyboard transparency. This was not merely a change of colour: transparency allowed the geometry to coexist visually with other work rather than cover it entirely. The HTML, historical C, Swift and Rust branches extend the experiment rather than erase its earlier stages. Their presence is not proof of successful compilation on every target.

The C# branch brings the Rust milestone's 47-key design to a Windows desktop window with adjustable opacity, a resizable wheel, editable text and speech. Earlier machines could have implemented simpler variants; the availability of colour displays, operating-system window compositing, inexpensive RAM, accessible development frameworks and speech engines greatly reduces the effort required for a responsive, audio-assisted implementation. This is a plausible explanation of why this particular combination emerged in the author's 2026 project, not a claim that no one could have invented a circular keyboard earlier.

## Modern reference hardware: Lenovo Yoga Pro 9i Aura Edition (16-inch, Gen 11)

Lenovo documents the following Gen 11 configuration and platform options [1–3]:

| Component | Reference specification |
| --- | --- |
| CPU | Intel Core Ultra 9 386H, 16 cores / 16 threads, up to 4.9 GHz |
| Dedicated AI processor | NPU, up to 50 TOPS (50 trillion operations per second) |
| GPU | Optional NVIDIA RTX 5070 laptop GPU, 12 GB GDDR7, up to 798 advertised peak AI TOPS |
| RAM | Option of 64 GB LPDDR5X-7467, soldered |
| Storage | Example configuration with 1 TB PCIe NVMe SSD |
| Display | Platform option of 16-inch 3.2K tandem OLED, up to 1,600 nits peak HDR |
| Operating system | Windows 11; Copilot+ PC platform |

The GPU and NPU performance figures are vendor peak estimates, not equivalent to guaranteed language-model throughput. Memory capacity, precision, model size, software and power all matter. The C# prototype does not yet call a local LLM, GPU or NPU. It uses ordinary Windows graphics and installed Windows speech; adding compatible local AI via Windows ML/ONNX is a future extension.

Lenovo NZ's listing shows NZ$4,999 including GST for a Gen 11 build-to-order listing [4]. The exact selected specification is not confirmed at that price. The US launch estimate announced at CES was US$1,899.99 for a starting configuration [5]; this is neither an actual current US quote nor necessarily the same specification. At the 30 December reference exchange rate of US$0.5359 per NZ$1, NZ$4,999 converts to about US$2,679 [6].

## The price of computing expressed in gold

Rather than compare nominal dollars alone, compare the troy ounces of gold each machine's price would have purchased in its own year, and then revalue that same quantity at the December 2026 gold price. This is not a CPI inflation adjustment or a measure of actual modern resale value.

Market reference: Reuters reported spot gold at US$3,528.97 per troy ounce on 30 December 2026, at 19:05 GMT [7]. The 30 December NZD/USD historical reference of 0.5359 [6] gives an indicative NZ$6,585 per troy ounce (about NZ$212 per gram). These observations are not perfectly simultaneous; the estimate omits dealer spreads, taxes and fabrication premiums. One troy ounce is 31.1034768 grams.

| Historical or current hardware benchmark | Period price | Period gold US$/troy oz | Troy oz of gold | Gold grams | Equivalent at 2026 gold price (NZ$) |
| --- | ---: | ---: | ---: | ---: | ---: |
| 1981 IBM PC 5150, base, without disk drive [8] | US$1,565 | 459.75 | 3.404 | 105.88 | 22,416 |
| 1981 IBM PC with display, drives and printer, illustrative [8] | ~US$4,565 | 459.75 | 9.929 | 308.84 | 65,386 |
| 1997 Compaq Presario 4504, representative Windows 95-era PC, monitor separate [9] | US$999 | 331.17 | 3.017 | 93.83 | 19,865 |
| 2012 Mac mini i5 base, Swift-era reference hardware (Swift released later) [10] | US$599 | 1,669.58 | 0.359 | 11.16 | 2,363 |
| 2014 Raspberry Pi B+, bare board, Python/Rust reference (Rust 1.0 released 2015) [11] | US$35 | 1,265.58 | 0.0277 | 0.86 | 182 |
| 2026 Lenovo Yoga Pro 9i Gen 11 [4] | NZ$4,999 (~US$2,679) | 3,528.97 | 0.759 | 23.61 | 4,999 |

Historical denominators are calendar-year averages [12], not exact purchase-day prices. Actual purchase prices for the author's studio hardware, accessories and later upgrades are not known; the named computers are representative benchmarks, not a personal accounting of expenditure. A Mac mini and bare Raspberry Pi exclude peripherals. Ancient and mechanical stages have no comparable consumer price in this table. Languages do not themselves have a hardware purchase price.

The 2026 laptop therefore represents about three quarters of a troy ounce of gold, whereas the illustrative fully equipped 1981 PC represented nearly ten ounces: roughly thirteen times the laptop's gold cost. That comparison is especially striking beside the gains in memory, colour display, portability, processing, storage and sound. It does not imply an older computer would have been capable of running the modern WPF application unmodified.

## Source and build

- Program.cs: native C# Windows Presentation Foundation (WPF) source.
- YoungCircularKeyboard.csproj: .NET 10 Windows project file.
- Build-Windows.cmd: creates a self-contained Windows x64 executable and runs geometry checks.
- .github/workflows/windows-csharp.yml: optional manual GitHub Actions build for a standalone project at the repository root.
- LICENSE: MIT licence, consistent with the prior Rust edition.

Extract the ZIP into its own folder on a Windows 11 x64 PC, install the [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0), and double-click Build-Windows.cmd. Alternatively run:

```powershell
dotnet run --project YoungCircularKeyboard.csproj
dotnet publish YoungCircularKeyboard.csproj -c Release -r win-x64 --self-contained true -p:PublishSingleFile=true -p:IncludeNativeLibrariesForSelfExtract=true -o publish
```

Open publish/YoungCircularKeyboard.exe after a successful build. The compiled self-contained binary is intended to be redistributable without installing the SDK on each target machine. Speech depends on the installed Windows SAPI desktop voice. Nothing is automatically uploaded, and the app does not collect or transmit text.

For GitHub, preserve earlier editions. Upload this README separately, and the ZIP as an archive or release asset. To browse/build the source directly on GitHub, extract the ZIP and upload the directory contents into a dedicated csharp folder. For the optional workflow, place its YAML under the repository's root .github/workflows, and adjust the publish project path to csharp/YoungCircularKeyboard.csproj if using that subfolder. Run the workflow from Actions and download the artifact after a successful build. A ZIP alone is not an executable or an extracted source tree.

### Implemented in the source

- Same alphabet, outer digits and symbols, and four central controls as the Rust geometry.
- Caps, Return, Back, Space, a conventional editable text area and explicit clipboard copy.
- Movable, resizable, optionally always-on-top window, with 35–100% opacity.
- Read aloud and Stop audio using local Windows desktop text-to-speech.
- A geometry self-test; controls have accessibility names.

### Verification and limitations

The source and project have been assembled and the 47-key geometry has been independently checked. No Windows compiler/runtime is available in the authoring environment, so the actual C# build, self-test executable, visual behaviour, speech and deployment remain unverified. No compiled EXE is bundled. The keyboard edits its own text field; use Copy text and paste into other applications. It is not yet a system-wide Windows input method, and speech recognition, original recording playback, spherical navigation, global right-click activation and AI-powered predictions are not implemented in this branch. The Python and Rust milestones remain separate; this is a port of the Rust layout, not a reproduction of every Python feature.

## References and notes

1. [Lenovo PSREF, Yoga Pro 9 16IPH11](https://psref.lenovo.com/Product/Yoga_Pro_9_16IPH11).
2. [Lenovo detailed platform processor and GPU specifications](https://psref.lenovo.com/Product/Yoga/Yoga_Pro_9_16IPH11?tab=model).
3. [Lenovo configuration 83SF001JMX](https://psref.lenovo.com/Detail/Yoga/Yoga_Pro_9_16IPH11?M=83SF001JMX).
4. [Lenovo NZ, Boxing Day OLED listings](https://www.lenovo.com/buy/nz/en/our-best-boxing-day-deals-for-120hz-oled-laptops-0afz00a), consulted 31 December 2026.
5. [Lenovo CES 2026 announcement and estimated starting prices](https://news.lenovo.com/pressroom/press-releases/lenovo-at-ces-2026-smarter-ai-for-more-intuitive-and-connected-pc-experiences/).
6. [NZD/USD historical exchange rate](https://www.investing.com/currencies/nzd-usd-historical-data), 30 December 2026.
7. [Reuters, gold market report, 30 December 2026](https://www.reuters.com/world/india/gold-holds-steady-markets-await-fed-minutes-rate-clues-2026-12-30/).
8. [IBM, history of the 5150 personal computer](https://www.ibm.com/history/personal-computer).
9. [PC World, October 1997, CDW advertisement](https://vintageapple.org/pcworld/pdf/PC_World_9710_October_1997.pdf#page=178).
10. [MacRumors, 23 October 2012, Mac mini prices](https://www.macrumors.com/2012/10/23/APPLE-INTRODUCES-NEW-MAC-MINI-WITH-FASTER-PROCESSORS-AND-QUAD-CORE-OPTION/); [Apple NZ launch release](https://www.apple.com/nz/newsroom/2012/10/23All-New-iMac-Features-Stunning-Design-Brilliant-Display-Faster-Performance/) also records NZ$949 for the base Mac mini.
11. [Raspberry Pi, launch of Model B+, 14 July 2014](https://www.raspberrypi.com/news/introducing-raspberry-pi-model-b-plus/).
12. [Historical annual gold averages](https://mljar.com/data/commodities/gold/), 1981, 1997, 2012 and 2014.
13. [Computer History Museum, Babbage engines](https://www.computerhistory.org/babbage/engines/) and [Jacquard punched cards](https://www.computerhistory.org/storageengine/punched-cards-control-jacquard-loom/).
14. [Microsoft Windows ML](https://learn.microsoft.com/windows/ai/new-windows-ml/overview) and [single-file .NET deployment](https://learn.microsoft.com/en-us/dotnet/core/deploying/single-file/).
15. The author's Python v0.9.5.4, historical C and Rust milestone 1.0 sources and documentation, with their respective verification notes.

## P.S. — A new limit in the age of conversation

During the final week of December 2026 I undertook much of this collaborative development using conversational voice. I recall encountering my AI usage allowance approximately three times. At the time my monthly subscription cost me around NZ$39; a higher subscription tier represented a substantial additional expense. The precise cause of each interruption and the allowances of other plans were not independently measured. This is a personal production note, not a claim that another subscription would necessarily eliminate all limits.

For someone with dyslexia, the ability to work through spoken conversation has been a particularly meaningful part of the project. It allowed me to discuss historical questions, develop programs and preserve their intellectual context through the spoken word, which is itself part of the story of the circular keyboard.

## P.P.S. — The limitations of publication

Readers of the GitHub collection may notice omissions, uneven documentation or files supplied in different formats. During these closing days of 2026, I experienced practical difficulties downloading, opening and transferring some of the generated source files and archives to GitHub. I sometimes uploaded ZIP files without being able to inspect them first. Time constraints prevented us from resolving every difficulty before the year ended, and we sometimes resorted to text rather than voice, or to plain-text versions of the source.

Any sparseness in this archive should therefore be understood in the context of the hardware, software, subscription and publication constraints under which the work was undertaken, rather than as a lack of diligence or attention to the historical record. The underlying concept and earlier milestones are preserved to the extent documented, with remaining work openly identified for future contributors.

## P.P.P.S. — Token anxiety and a message in a bottle

I came to think of this as “token anxiety”, rather like the range anxiety of an electric vehicle driver: the fear of being cut off before reaching the destination. On one occasion I recall waiting roughly four hours for access to resume. That was my experience, not a verified reset interval for every user.

I had only been using conversational voice in this way for about two weeks. The Raspberry Pi B+ of 2014 seemed remarkably recent, yet the pace of change had opened up a multitude of other projects. Perhaps future readers will smile at the limits described here. I offer this collection as a message in a bottle, cast upon the sea at the close of 2026: a small piece of technological journalism and a record of what it felt like to create at this particular moment in history.

**Roderick J. Young**  
Hamilton, New Zealand  
31 December 2026
