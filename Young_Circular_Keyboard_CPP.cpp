/*
 Young Circular Keyboard — C++ milestone
 Concept and copyright (c) 2026 Roderick J. Young, Hamilton, New Zealand.
 31 December 2026. Developed with ChatGPT.

 From DOS and Windows 95 to a portable circular and spherical architecture.
 In 1997 the author recalls working with analogue-to-digital audio hardware
 attached to a Windows 95 computer during a commercial Southland CD project,
 Cuts Deeper Than a Knife, performed by Maire Hazelmore (recalled spelling).
 The album, production credits and historical priority await archival checking.
 The audio experience helped inform the 2026 circular keyboard project.

 This is a new C++17 prototype, not a 1997 program or a full Python port.
 The same geometry drives a terminal demonstration and an exported browser UI.
 The spherical transform is a mathematical foundation, not a 3D keyboard UI.
 Browser speech synthesis uses available system voices; microphone recognition
 and system-wide keyboard injection are intentionally not implemented.
 No original recordings are bundled. Local audio selection remains on-device.

 Build: g++ -std=c++17 -O2 -Wall -Wextra Young_Circular_Keyboard_CPP.cpp -o young
 On macOS substitute clang++ if needed. Run ./young --test or ./young --html
 then open young_cpp.html in a browser. Run ./young for the terminal demo.
 On Windows with a modern C++ compiler, build and run young.exe equivalently.

 MIT License
 Permission is hereby granted, free of charge, to any person obtaining a copy
 of this software and associated documentation files (the "Software"), to deal
 in the Software without restriction, including without limitation the rights
 to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
 copies of the Software, and to permit persons to whom the Software is
 furnished to do so, subject to the following conditions:
 The above copyright notice and this permission notice shall be included in all
 copies or substantial portions of the Software.
 THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
 IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
 FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
 AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
 LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
 OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
 SOFTWARE.
*/
#include <cmath>
#include <cctype>
#include <fstream>
#include <iostream>
#include <sstream>
#include <string>
#include <vector>
#include <stdexcept>

constexpr double pi = 3.14159265358979323846;
struct Point { double x, y; };
struct Point3 { double x, y, z; };
struct Key { std::string label, action; Point p; double radius; bool square; };

class Geometry {
public:
    static Point polar(double r, double angle) {
        return {0.5 + r * std::sin(angle), 0.5 - r * std::cos(angle)};
    }
    // Colatitude is measured from +z; azimuth follows the circular layout.
    static Point3 spherical(double r, double azimuth, double colatitude) {
        return {r * std::sin(colatitude) * std::sin(azimuth),
                -r * std::sin(colatitude) * std::cos(azimuth),
                r * std::cos(colatitude)};
    }
    static std::vector<Key> layout() {
        std::vector<Key> keys;
        std::string alphabet = "abcdefghijklmnopqrstuvwxyz";
        for (int i = 0; i < 26; ++i) {
            std::string s(1, alphabet[i]);
            keys.push_back({s,s,polar(.29,2*pi*i/26),.29*std::sin(pi/26)*.95,false});
        }
        const double positions[] = {0,2.5,5,8,10.5,13,15.5,18,21.5,23.5};
        for (int i = 0; i < 10; ++i) {
            auto s = std::to_string(i);
            keys.push_back({s,s,polar(.36,2*pi*positions[i]/26),.0325,true});
        }
        std::string punct = ".,?!@-_";
        for (int i = 0; i < 7; ++i) {
            std::string s(1,punct[i]);
            keys.push_back({s,s,{.5+(i-3)*.085,.075},.0325,false});
        }
        keys.push_back({"Return","return",{.5,.5},.075,false});
        keys.push_back({"Back","back",{.37,.62},.065,false});
        keys.push_back({"Space","space",{.63,.62},.065,false});
        keys.push_back({"Caps","caps",{.5,.35},.055,false});
        return keys;
    }
    static const Key* hit(const std::vector<Key>& keys, Point p) {
        for (const auto& k:keys) {
            double dx=p.x-k.p.x, dy=p.y-k.p.y;
            if (k.square ? (std::abs(dx)<=k.radius && std::abs(dy)<=k.radius)
                         : (dx*dx+dy*dy<=k.radius*k.radius)) return &k;
        }
        return nullptr;
    }
};

class Keyboard {
    std::string text_;
    bool caps_ = false;
public:
    void select(const std::string& action) {
        if (action=="caps") caps_=!caps_;
        else if (action=="back") { if (!text_.empty()) text_.pop_back(); }
        else if (action=="return") text_+='\n';
        else if (action=="space") text_+=' ';
        else if (action.size()==1) text_+=caps_ ? static_cast<char>(std::toupper(static_cast<unsigned char>(action[0]))) : action[0];
    }
    const std::string& text() const { return text_; }
};

void check(bool ok, const char* description) {
    if (!ok) throw std::runtime_error(description);
}
void test() {
    auto keys=Geometry::layout();
    check(keys.size()==47,"key count");
    for (const auto& k:keys) {
        auto selected=Geometry::hit(keys,k.p);
        check(selected && selected->action==k.action,"key centre hit");
    }
    check(!Geometry::hit(keys,{0,0}),"outside hit");
    auto a=Geometry::polar(.29,0);
    check(std::abs(a.x-.5)<1e-10 && std::abs(a.y-.21)<1e-10,"A at top");
    auto p=Geometry::spherical(2,1.2,.9);
    check(std::abs(p.x*p.x+p.y*p.y+p.z*p.z-4)<1e-10,"sphere radius");
    Keyboard kb;
    for (auto s:{"caps","h","caps","i","space","x","back","return","0"}) kb.select(s);
    check(kb.text()=="Hi \n0","editing and caps");
    std::cout<<"PASS: 47 key centres, outside hit, polar geometry, sphere radius, text editing.\n";
}

void export_html(const std::string& path) {
    std::ofstream out(path);
    if (!out) throw std::runtime_error("Cannot create HTML file");
    out<<R"HTML(<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>Young Circular Keyboard — C++</title><style>
*{box-sizing:border-box}body{margin:0;background:#121d2a;color:#f1f5f9;font:16px system-ui,sans-serif}main{max-width:650px;margin:auto;padding:16px}h1{font-size:clamp(20px,5vw,30px);margin:0 0 4px}p{color:#afc3d6;font-size:14px}textarea{width:100%;min-height:90px;padding:12px;border-radius:10px;background:#f8fafc;color:#142333;font:18px system-ui;border:0;resize:vertical}.board{position:relative;width:100%;aspect-ratio:1;border-radius:50%;background:radial-gradient(circle,#263b4b,#172333 73%,#121d2a 74%);margin:8px 0}.key{position:absolute;transform:translate(-50%,-50%);border:1px solid #d0dce8;border-radius:50%;background:#fff;color:#152536;padding:0;font-size:clamp(10px,2.7vw,17px);font-weight:650;cursor:pointer}.key.square{background:#b9d9f5;border-radius:5px}.key.control{background:#f4d8a0;font-size:clamp(10px,2.2vw,15px)}.key:active,.key[aria-pressed=true]{background:#ffb950}.key:focus-visible,button:focus-visible{outline:3px solid #ffbf47;outline-offset:2px}.audio{display:flex;gap:8px;flex-wrap:wrap;margin:10px 0}.audio button{border:0;background:#d0e5f4;color:#142333;padding:10px 14px;border-radius:7px;font-weight:600}audio{width:100%;margin-top:8px}footer{font-size:13px;color:#afc3d6;margin:12px 0}</style></head><body><main><h1>Young Circular Keyboard</h1><p>C++ prototype · Roderick J. Young · 31 December 2026</p><label for="text">Your text</label><textarea id="text" spellcheck="false"></textarea><div class="board" aria-label="Circular keyboard">
)HTML";
    for (const auto& k:Geometry::layout()) {
        bool control=k.action.size()>1 || (k.label.size()==1 && std::ispunct(static_cast<unsigned char>(k.label[0])));
        out<<"<button type=\"button\" class=\"key"<<(k.square?" square":"")<<(control?" control":"")<<"\" data-action=\""<<k.action<<"\""<<(k.action=="caps"?" aria-pressed=\"false\"":"")<<" style=\"left:"<<100*k.p.x<<"%;top:"<<100*k.p.y<<"%;width:"<<200*k.radius<<"%;height:"<<200*k.radius<<"%\">"<<k.label<<"</button>\n";
    }
    out<<R"HTML(</div><div class="audio"><button id="speak">Read aloud</button><button id="stop">Stop audio</button></div><label for="recording">Play a local recording (optional)</label><input id="recording" type="file" accept="audio/*"><audio id="player" controls></audio><p id="status" role="status"></p><footer>Concept and copyright © 2026 Roderick J. Young. MIT software licence. Experimental prototype; edits text within this page.</footer></main><script>
const text=document.getElementById('text'), keys=document.querySelectorAll('.key'), status=document.getElementById('status'), player=document.getElementById('player');let caps=false, url=null;
keys.forEach(k=>{k.addEventListener('mousedown',e=>e.preventDefault());k.addEventListener('click',()=>{const a=k.dataset.action;if(a==='caps'){caps=!caps;k.setAttribute('aria-pressed',String(caps));keys.forEach(b=>{if(/^[a-z]$/.test(b.dataset.action))b.textContent=caps?b.dataset.action.toUpperCase():b.dataset.action});return}let start=text.selectionStart,end=text.selectionEnd;if(a==='back'){if(start===end)start=Math.max(0,start-1);text.setRangeText('',start,end,'end')}else{text.setRangeText(a==='return'?'\n':a==='space'?' ':caps?a.toUpperCase():a,start,end,'end')}text.focus()})});
document.getElementById('speak').onclick=()=>{if(!('speechSynthesis'in window)){status.textContent='Speech synthesis is unavailable in this browser.';return}player.pause();speechSynthesis.cancel();if(text.value.trim()){const u=new SpeechSynthesisUtterance(text.value);u.onerror=()=>status.textContent='Speech playback was unavailable.';speechSynthesis.speak(u)}else status.textContent='Enter some text first.'};document.getElementById('stop').onclick=()=>{if('speechSynthesis'in window)speechSynthesis.cancel();player.pause();status.textContent=''};document.getElementById('recording').onchange=e=>{player.pause();if(url)URL.revokeObjectURL(url);const file=e.target.files[0];if(file){url=URL.createObjectURL(file);player.src=url;status.textContent='Recording loaded. Press play.'}else{player.removeAttribute('src');player.load();url=null;status.textContent=''}};
</script></body></html>)HTML";
    if(!out) throw std::runtime_error("HTML write failed");
    std::cout<<"Created "<<path<<"\n";
}

int main(int argc,char** argv) {
    try {
        if (argc>1 && std::string(argv[1])=="--test") {test();return 0;}
        if (argc>1 && std::string(argv[1])=="--html") {export_html(argc>2?argv[2]:"young_cpp.html");return 0;}
        auto keys=Geometry::layout();Keyboard kb;std::string line;
        std::cout<<"Young Circular Keyboard | C++ prototype\nEnter a key (a-z, 0-9, punctuation, caps, back, space, return), or x y in normalized coordinates, or quit.\n";
        while(std::cout<<"> " && std::getline(std::cin,line) && line!="quit") {
            std::istringstream input(line);Point p;std::string extra;
            if(input>>p.x>>p.y && !(input>>extra)) {
                auto key=Geometry::hit(keys,p);if(key)kb.select(key->action);else std::cout<<"No key at that position.\n";
            } else {
                bool found=false;for(const auto& key:keys)if(key.action==line){kb.select(line);found=true;break;}
                if(!found)std::cout<<"Unknown key.\n";
            }
            std::cout<<kb.text()<<"\n";
        }
        return 0;
    } catch(const std::exception& e) {std::cerr<<e.what()<<"\n";return 1;}
}
