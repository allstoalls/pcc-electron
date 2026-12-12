'use t2 static'
// Pinned native public clipboard metadata; no host operation executes here.
export interface ClipboardMethod {name:string;length:number;text:string;async:boolean}
export function jsClipboardMethods():ClipboardMethod[]{return [
{name:"clear",length:0,text:"()=>e.clear()",async:false},
{name:"has",length:1,text:"t=>e.has(t)",async:false},
{name:"readText",length:0,text:"()=>e.readText()",async:false},
{name:"writeText",length:1,text:"t=>e.writeText(t)",async:false},
{name:"read",length:0,text:"async()=>(await e.read()).map(e=>o.ClipboardItem[o.kFromNative](e))",async:true},
{name:"write",length:1,text:"async t=>{if(!Array.isArray(t))throw new TypeError(\"clipboard.write expects an array of ClipboardItem\");const r=[];for(const e of t){if(!(e instanceof o.ClipboardItem))throw new TypeError(\"clipboard.write expects an array of ClipboardItem\");r.push(await e[o.kToNative]())}return e.write(r)}",async:true},
]}
