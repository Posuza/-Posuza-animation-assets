// Reference-based crop tool. No placeholder vector fallback.
const $=id=>document.getElementById(id);
const actors=window.HUMAN_CHARACTERS;
const src=new Image(), canvas=$("pose"), ctx=canvas.getContext("2d");
let rect=null, anchor=null, serial=0;
for(const a of actors)$("actor").add(new Option(a.name,a.id));
function actor(){return actors.find(a=>a.id===$("actor").value);}
function render(){if(!src.naturalWidth||!rect)return;const [x,y,w,h]=rect;canvas.width=Math.max(1,Math.round(w));canvas.height=Math.max(1,Math.round(h));ctx.clearRect(0,0,canvas.width,canvas.height);ctx.drawImage(src,x,y,w,h,0,0,canvas.width,canvas.height);$("status").textContent="Crop: "+canvas.width+" × "+canvas.height+" px. Review edges before rigging.";}
function drawSelection(){const box=$("selection");if(!rect||!src.naturalWidth){box.hidden=true;return;}box.hidden=false;box.style.left=rect[0]/src.naturalWidth*100+"%";box.style.top=rect[1]/src.naturalHeight*100+"%";box.style.width=rect[2]/src.naturalWidth*100+"%";box.style.height=rect[3]/src.naturalHeight*100+"%";}
function preset(){const a=actor(),p=a.presets[$("view").value];if(!p||!a.basis){rect=null;canvas.width=1;canvas.height=1;drawSelection();$("status").textContent="Drag a box around an individual full-body pose on the source sheet.";return;}rect=p.map((v,i)=>v*(i%2?src.naturalHeight/a.basis[1]:src.naturalWidth/a.basis[0]));drawSelection();render();}
function load(){const a=actor(),id=++serial;rect=null;drawSelection();$("view").replaceChildren(new Option("Manual crop",""));for(const v of Object.keys(a.presets))$("view").add(new Option(v.replaceAll("_"," "),v));if(a.presets.front)$("view").value="front";src.onload=()=>{if(id!==serial)return;$("sheet").src=src.src;preset();};src.onerror=()=>{$("status").textContent="Source unavailable. No substitute will be used.";};src.src="../"+a.source;}
function point(e){const r=$("sheet").getBoundingClientRect();return [Math.max(0,Math.min(src.naturalWidth,(e.clientX-r.left)/r.width*src.naturalWidth)),Math.max(0,Math.min(src.naturalHeight,(e.clientY-r.top)/r.height*src.naturalHeight))];}
const zone=$("sheetWrap");zone.addEventListener("pointerdown",e=>{if(!src.naturalWidth)return;anchor=point(e);zone.setPointerCapture(e.pointerId);$("view").value="";});
zone.addEventListener("pointermove",e=>{if(!anchor)return;const p=point(e);rect=[Math.min(anchor[0],p[0]),Math.min(anchor[1],p[1]),Math.abs(p[0]-anchor[0]),Math.abs(p[1]-anchor[1])];drawSelection();});
zone.addEventListener("pointerup",()=>{anchor=null;if(rect&&rect[2]>2&&rect[3]>2)render();});
zone.addEventListener("pointercancel",()=>{anchor=null;});
$("actor").onchange=load;$("view").onchange=preset;
$("save").onclick=()=>{if(!rect||rect[2]<2||rect[3]<2)return;try{canvas.toBlob(blob=>{if(!blob)return;const a=document.createElement("a");const url=URL.createObjectURL(blob);a.href=url;a.download=actor().id+"_"+($("view").value||"custom")+".png";a.click();setTimeout(()=>URL.revokeObjectURL(url),1000);},"image/png");}catch(e){$("status").textContent="PNG export requires a local HTTP server. Run python3 -m http.server 8000 from the repository.";}};load();
