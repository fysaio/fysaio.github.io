// Seeded random so torn edges are the same on every load
function rng(seed){return function(){seed|=0;seed=seed+0x6D2B79F5|0;let t=Math.imul(seed^seed>>>15,1|seed);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296}}

// Torn top edge on every .sec.torn
document.querySelectorAll(".sec.torn").forEach((el,i)=>{
  const r=rng(7+i*13),n=48,pts=[];
  for(let k=0;k<=n;k++)pts.push((k/n*100).toFixed(2)+"% "+Math.round(4+14*r())+"px");
  el.style.clipPath="polygon("+pts.join(",")+",100% 100%,0 100%)";
});

// Ticker
const ticker=document.getElementById("ticker");
if(ticker){const chunk=["TECHNOLOGY","POLICY","SYSTEMS","AFRICA","BUILD IN PUBLIC"].join("  /  ")+"  /  ";ticker.textContent=chunk.repeat(8)}

// Assemble mailto links without a plain-text address in the HTML
(function(){
  const codes=[111,108,117,119,97,102,105,115,97,121,111,56,56,56,56,64,103,109,97,105,108,46,99,111,109];
  const addr=String.fromCharCode.apply(null,codes);
  document.querySelectorAll("[data-email-link]").forEach(el=>{el.href="mailto:"+addr});
})();

// Mobile menu
(function(){
  const btn=document.querySelector("[data-menu-toggle]"),menu=document.getElementById("mobile-menu");
  if(!btn||!menu)return;
  const open=()=>{menu.hidden=false;btn.setAttribute("aria-expanded","true");document.body.style.overflow="hidden"};
  const close=()=>{menu.hidden=true;btn.setAttribute("aria-expanded","false");document.body.style.overflow=""};
  btn.addEventListener("click",open);
  menu.querySelector("[data-menu-close]").addEventListener("click",close);
  menu.querySelectorAll("a").forEach(a=>a.addEventListener("click",close));
  document.addEventListener("keydown",e=>{if(e.key==="Escape"&&!menu.hidden)close()});
})();

// Kit form confirmation message
document.querySelectorAll(".subscribe-embed").forEach(wrap=>{
  const msg="Check your email and click the link to confirm.";
  const apply=()=>{const a=wrap.querySelector(".formkit-alert-success");if(a&&a.textContent.trim().length>0&&a.textContent.trim()!==msg)a.textContent=msg};
  if("MutationObserver" in window)new MutationObserver(apply).observe(wrap,{childList:true,subtree:true,characterData:true});
});

// Torn edges on all four sides of decorative patches
document.querySelectorAll("[data-torn]").forEach((el,idx)=>{
  const r=rng(101+idx*13),n=18,amp=9,pts=[];
  for(let i=0;i<=n;i++)pts.push((i/n*100).toFixed(1)+"% "+Math.round(amp*r())+"px");
  for(let i=1;i<n;i++)pts.push("calc(100% - "+Math.round(amp*r())+"px) "+(i/n*100).toFixed(1)+"%");
  for(let i=n;i>=0;i--)pts.push((i/n*100).toFixed(1)+"% calc(100% - "+Math.round(amp*r())+"px)");
  for(let i=n-1;i>0;i--)pts.push(Math.round(amp*r())+"px "+(i/n*100).toFixed(1)+"%");
  el.style.clipPath="polygon("+pts.join(",")+")";
});
