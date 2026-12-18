document.documentElement.classList.add('js');
const menu=document.querySelector('.menu'),nav=document.querySelector('#navigation');
if(menu&&nav){menu.addEventListener('click',()=>{const open=menu.getAttribute('aria-expanded')==='true';menu.setAttribute('aria-expanded',String(!open));menu.setAttribute('aria-label',open?'Abrir menú':'Cerrar menú');nav.classList.toggle('open',!open)});nav.addEventListener('click',()=>{menu.setAttribute('aria-expanded','false');nav.classList.remove('open')});document.addEventListener('keydown',e=>{if(e.key==='Escape'){menu.setAttribute('aria-expanded','false');nav.classList.remove('open')}})}
const reduced=matchMedia('(prefers-reduced-motion: reduce)');
if('IntersectionObserver' in window&&!reduced.matches){const observer=new IntersectionObserver(entries=>{for(const e of entries)if(e.isIntersecting){e.target.classList.add('visible');observer.unobserve(e.target)}},{threshold:.08});document.querySelectorAll('.reveal').forEach(el=>observer.observe(el))}else document.querySelectorAll('.reveal').forEach(el=>el.classList.add('visible'));
const systems=[
 {name:'Conectividad',desc:'Fibra óptica, cableado estructurado y redes.',key:'conectividad',color:'#55d7ff'},
 {name:'Infraestructura crítica',desc:'Data centers, respaldo UPS y climatización de precisión.',key:'infraestructura',color:'#86bfff'},
 {name:'Energía',desc:'Energía solar, sistemas eléctricos y puesta a tierra.',key:'energia',color:'#ffcf8a'},
 {name:'Seguridad electrónica',desc:'Videovigilancia, control de acceso y alarmas.',key:'seguridad',color:'#62ecce'},
 {name:'Protección contra incendios',desc:'Detección, supresión y sistemas de respuesta.',key:'incendios',color:'#ff9d85'},
 {name:'Entornos inteligentes',desc:'Multimedia, automatización y sistemas hospitalarios.',key:'entornos',color:'#c0a7ff'}];
const canvas=document.getElementById('twin');
if(canvas){const ctx=canvas.getContext('2d');if(ctx){let selected=0,raf=0,visible=true,w=0,h=0,s=1,origin=[0,0],phase=0,points=[];
const buttons=[...document.querySelectorAll('[data-system]')];
function select(index,focus=false){selected=index;buttons.forEach((b,i)=>b.setAttribute('aria-pressed',String(i===index)));let v=systems[index];document.getElementById('system-title').textContent=v.name;document.getElementById('system-desc').textContent=v.desc;document.getElementById('canvas-label').textContent=v.name.toUpperCase();const link=document.getElementById('system-link');link.href='servicios.html#'+v.key;link.setAttribute('aria-label','Ver detalles de '+v.name);if(focus)buttons[index].focus();if(reduced.matches)draw(0)}
buttons.forEach((b,i)=>{b.addEventListener('click',()=>select(i));b.addEventListener('keydown',e=>{if(['ArrowRight','ArrowDown','ArrowLeft','ArrowUp'].includes(e.key)){e.preventDefault();const dir=e.key==='ArrowRight'||e.key==='ArrowDown'?1:-1;select((i+dir+6)%6,true)}})});
const project=(x,y,z)=>[origin[0]+(x-y)*s*.88,origin[1]+(x+y)*s*.39-z*s];
const poly=(pts,fill,stroke='#36576d',line=1)=>{ctx.beginPath();pts.forEach((p,i)=>{i?ctx.lineTo(...p):ctx.moveTo(...p)});ctx.closePath();if(fill){ctx.fillStyle=fill;ctx.fill()}if(stroke){ctx.strokeStyle=stroke;ctx.lineWidth=line;ctx.stroke()}};
function box(x,y,z,dx,dy,dz,colors,stroke='#30576d'){const p=(a,b,c)=>project(x+a,y+b,z+c);poly([p(dx,0,0),p(dx,dy,0),p(dx,dy,dz),p(dx,0,dz)],colors[1],stroke);poly([p(0,dy,0),p(dx,dy,0),p(dx,dy,dz),p(0,dy,dz)],colors[2],stroke);poly([p(0,0,dz),p(dx,0,dz),p(dx,dy,dz),p(0,dy,dz)],colors[0],stroke);}
function line(coords,color,width=1,glow=false){ctx.beginPath();coords.forEach((p,i)=>{const xy=project(...p);i?ctx.lineTo(...xy):ctx.moveTo(...xy)});ctx.lineWidth=width;ctx.strokeStyle=color;if(glow){ctx.shadowBlur=11;ctx.shadowColor=color}ctx.stroke();ctx.shadowBlur=0;}
const floor=['#294a60','#152d41','#1c3b50'];const equipment=['#547485','#142f43','#2b4c5e'];
function node(x,y,z,i){const p=project(x,y,z);points[i]=p;ctx.save();ctx.shadowBlur=i===selected?18:7;ctx.shadowColor=systems[i].color;ctx.fillStyle=i===selected?systems[i].color:'#a4c4d0';ctx.beginPath();ctx.arc(p[0],p[1],i===selected?6:3.4,0,Math.PI*2);ctx.fill();ctx.restore();ctx.strokeStyle=i===selected?systems[i].color:'#7e9da8';ctx.lineWidth=1;ctx.beginPath();ctx.arc(p[0],p[1],i===selected?11+Math.sin(phase)*2:8,0,Math.PI*2);ctx.stroke();if(i===selected){ctx.fillStyle='#061521';ctx.strokeStyle=systems[i].color;const label=systems[i].name;ctx.font='600 '+Math.max(10,w/63)+'px Arial';const len=ctx.measureText(label).width+22;const bx=Math.max(7,Math.min(w-len-7,p[0]+16)),by=Math.max(8,p[1]-28);ctx.fillRect(bx,by,len,25);ctx.strokeRect(bx,by,len,25);ctx.fillStyle='#e5f8ff';ctx.fillText(label,bx+11,by+17)}}
function pathSignal(path,i,time){const active=i===selected;line(path,active?systems[i].color:'#3a718b',active?2:1,active);if(active&&!reduced.matches){const f=(time*.0005)%1,seg=Math.min(path.length-2,Math.floor(f*(path.length-1))),local=f*(path.length-1)-seg,p=path[seg].map((v,j)=>v+(path[seg+1][j]-v)*local),q=project(...p);ctx.fillStyle='#fff';ctx.shadowColor=systems[i].color;ctx.shadowBlur=14;ctx.beginPath();ctx.arc(q[0],q[1],3.3,0,Math.PI*2);ctx.fill();ctx.shadowBlur=0}}
function draw(time){phase=time*.002;ctx.clearRect(0,0,w,h);if(!w||!h)return;const gradient=ctx.createRadialGradient(w*.5,h*.5,0,w*.5,h*.5,w*.7);gradient.addColorStop(0,'#16384c');gradient.addColorStop(.65,'#0a2030');gradient.addColorStop(1,'#071724');ctx.fillStyle=gradient;ctx.fillRect(0,0,w,h);
 for(let n=-20;n<=180;n+=10){line([[n,-20,-2],[n,170,-2]],'#173549',.6);line([[-20,n,-2],[180,n,-2]],'#173549',.6)}
 // Ground slab and three structural levels, with six separate equipment zones.
 box(-5,-5,-6,117,97,6,['#26485d','#102739','#19374c']);
 box(0,0,0,110,90,4,floor);box(0,0,4,110,90,1,['#16374d','#0d273a','#163348']);
 for(let x=0;x<110;x+=10)line([[x,0,5],[x,90,5]],'#35566a',.55);for(let y=0;y<90;y+=10)line([[0,y,5],[110,y,5]],'#35566a',.55);
 // Rear data centre room with insulated rack fronts.
 box(6,7,5,43,31,3,['#416475','#1a3848','#315264']);
 for(let n=0;n<4;n++){box(8+n*9,12,8,6.5,16,29,equipment);for(let j=0;j<7;j++)line([[8+n*9,28.1,11+j*3.5],[14.5+n*9,28.1,11+j*3.5]],selected===1?'#76c8fc':'#426b7a',1);for(let j=0;j<4;j++){let p=project(9+n*9,28.2,13+j*6);ctx.fillStyle=j%2?'#6dd9ff':'#6ff4ca';ctx.fillRect(p[0],p[1],2,2)}}
 // Elevated network cabinets and patch panel.
 box(57,6,5,47,29,3,['#35596c','#1a3848','#315264']);for(let n=0;n<3;n++){box(60+n*14,11,8,10,13,18,equipment);for(let j=0;j<4;j++)line([[60+n*14,24.1,11+j*3],[70+n*14,24.1,11+j*3]],selected===0?'#55d7ff':'#4d788d',1)}
 // Solar installation, tilted photovoltaic panel representation.
 box(7,43,6,43,36,3,['#354b58','#173446','#2c4959']);for(let x=10;x<46;x+=12)for(let y=46;y<76;y+=12){box(x,y,9,10,10,1,['#285d85','#183a56','#204e70'],selected===2?'#ffcf8a':'#5793ac');line([[x+5,y,10.2],[x+5,y+10,10.2]],'#6ea2ba',.6);line([[x,y+5,10.2],[x+10,y+5,10.2]],'#6ea2ba',.6)}
 // Controlled-access/security zone with camera pole.
 box(58,42,5,45,37,3,['#34566a','#163348','#27495e']);box(84,59,8,16,12,10,equipment);box(86,60,18,12,10,1,['#63bfd0','#163c4f','#305e72']);box(96,44,7,3,3,27,['#6e8892','#274c5b','#416b7b']);box(92,42,33,9,5,5,['#a2bfca','#3c5c6c','#597989']);line([[96,42,35],[68,54,11]],selected===3?'#62ecce':'#42677b',1.3,selected===3);
 // Fire-response cylinder bank.
 for(let n=0;n<3;n++){box(52+n*8,77,6,5,6,15,['#9f654e','#573b36','#734433'],selected===4?'#ffad90':'#897064');box(53+n*8,78,21,3,3,3,['#a8b5b8','#45596b','#687e83'])}
 // Intelligent environments zone: screens and workspace.
 box(8,81,5,35,6,3,['#40586c','#1e3d4d','#355064']);for(let n=0;n<3;n++){box(11+n*10,81,8,8,1,9,['#7ec7e1','#2e4558','#3e5e70']);box(14+n*10,82,8,1,2,3,equipment)}
 // Converging paths emphasize selected system without implying measured live status.
 const paths=[[[82,20,29],[82,38,6],[55,38,6],[55,45,6]],[[26,24,39],[26,37,6],[55,37,6],[55,45,6]],[[28,60,12],[28,40,6],[55,40,6],[55,45,6]],[[97,48,38],[97,40,6],[55,40,6],[55,45,6]],[[66,80,24],[66,56,6],[55,56,6],[55,45,6]],[[26,82,19],[26,56,6],[55,56,6],[55,45,6]]];
 paths.forEach((p,i)=>pathSignal(p,i,time));box(51,41,5,8,8,3,['#397ca0','#183a53','#245d7a'],'#70caff');paths.forEach((p,i)=>node(...p[0],i));
}
function resize(){let rect=canvas.getBoundingClientRect();const dpr=Math.min(devicePixelRatio||1,2);w=rect.width;h=rect.height;canvas.width=Math.max(1,Math.round(w*dpr));canvas.height=Math.max(1,Math.round(h*dpr));ctx.setTransform(dpr,0,0,dpr,0,0);s=Math.min(w/223,h/116);origin=[w*.5-(110-90)*s*.44,h*.48-(110+90)*s*.195+23*s];draw(0)}
function loop(t){raf=0;draw(t);if(visible&&!document.hidden&&!reduced.matches)raf=requestAnimationFrame(loop)}function start(){if(!raf&&visible&&!document.hidden&&!reduced.matches)raf=requestAnimationFrame(loop)}
new ResizeObserver(resize).observe(canvas);if('IntersectionObserver' in window)new IntersectionObserver(entries=>{visible=entries[0].isIntersecting;if(!visible&&raf){cancelAnimationFrame(raf);raf=0}else start()}).observe(canvas);document.addEventListener('visibilitychange',()=>{if(document.hidden&&raf){cancelAnimationFrame(raf);raf=0}else start()});reduced.addEventListener('change',()=>{if(reduced.matches){cancelAnimationFrame(raf);raf=0;draw(0)}else start()});canvas.addEventListener('click',e=>{const r=canvas.getBoundingClientRect();const x=e.clientX-r.left,y=e.clientY-r.top;let closest=points.map((p,i)=>({i,d:Math.hypot(p[0]-x,p[1]-y)})).sort((a,b)=>a.d-b.d)[0];if(closest&&closest.d<24)select(closest.i)});resize();start();}}
const form=document.querySelector('#contact-form');
if(form){const param=new URLSearchParams(location.search).get('servicio');if(param&&systems.some(s=>s.key===param))form.elements.servicio.value=param;form.addEventListener('submit',e=>{e.preventDefault();if(!form.reportValidity())return;const data=new FormData(form),system=systems.find(s=>s.key===data.get('servicio'))?.name||'Consulta general';const subject='Consulta WORKCORP — '+system;const body='Nombre y empresa: '+data.get('nombre')+'\nCorreo: '+data.get('email')+'\nSolución: '+system+'\n\nProyecto:\n'+data.get('mensaje');document.getElementById('form-status').textContent='Se abrirá tu aplicación de correo para que revises y envíes el mensaje. No se ha enviado ningún dato.';location.href='mailto:ventas@workcorpnicaragua.com?subject='+encodeURIComponent(subject)+'&body='+encodeURIComponent(body)})}
