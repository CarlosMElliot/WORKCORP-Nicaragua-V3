document.documentElement.classList.add('js');
const menu=document.querySelector('.menu'),nav=document.querySelector('#primary-nav');
function closeMenu(){if(menu&&nav){menu.setAttribute('aria-expanded','false');menu.setAttribute('aria-label','Abrir menú');nav.classList.remove('open')}}
if(menu&&nav){menu.addEventListener('click',()=>{const open=menu.getAttribute('aria-expanded')==='true';if(open)closeMenu();else{menu.setAttribute('aria-expanded','true');menu.setAttribute('aria-label','Cerrar menú');nav.classList.add('open')}});nav.addEventListener('click',closeMenu);document.addEventListener('keydown',e=>{if(e.key==='Escape')closeMenu()})}
const reduced=matchMedia('(prefers-reduced-motion: reduce)');
const revealEls=[...document.querySelectorAll('.reveal')];const countFmt=new Intl.NumberFormat('en-US');
function animateCount(el){const target=Number(el.dataset.count);if(!Number.isFinite(target)||reduced.matches){el.textContent=countFmt.format(target);return}let t0;const duration=1150;function frame(t){if(t0===undefined)t0=t;const x=Math.min((t-t0)/duration,1);el.textContent=countFmt.format(Math.round(target*(1-Math.pow(1-x,3))));if(x<1)requestAnimationFrame(frame)}requestAnimationFrame(frame)}
if('IntersectionObserver'in window&&!reduced.matches){const ob=new IntersectionObserver(entries=>{for(const e of entries)if(e.isIntersecting){e.target.classList.add('visible');e.target.querySelectorAll('.count').forEach(animateCount);ob.unobserve(e.target)}},{threshold:.09});revealEls.forEach(el=>ob.observe(el))}else revealEls.forEach(el=>el.classList.add('visible'));
const progress=document.querySelector('.reading-progress'),media=[...document.querySelectorAll('.parallax-image')];let scheduled=false;
function render(){scheduled=false;const max=document.documentElement.scrollHeight-innerHeight;progress?.style.setProperty('transform','scaleX('+Math.max(0,Math.min(1,max>0?scrollY/max:0))+')');if(reduced.matches)return;for(const img of media){const rect=img.parentElement.getBoundingClientRect();if(rect.bottom>0&&rect.top<innerHeight){const shift=(rect.top+rect.height/2-innerHeight/2)*-.025;img.style.setProperty('--parallax',Math.max(-15,Math.min(15,shift))+'px')}}}
function schedule(){if(!scheduled){scheduled=true;requestAnimationFrame(render)}}addEventListener('scroll',schedule,{passive:true});addEventListener('resize',schedule,{passive:true});reduced.addEventListener('change',()=>{if(reduced.matches){media.forEach(el=>el.style.removeProperty('--parallax'));revealEls.forEach(el=>el.classList.add('visible'));document.querySelectorAll('.count').forEach(el=>el.textContent=countFmt.format(Number(el.dataset.count)))}schedule()});schedule();
// Conversion events contain only event names, page and service category; no contact data.
window.dataLayer=window.dataLayer||[];
function leadEvent(event,fields={}){window.dataLayer.push({event,page:location.pathname,...fields});}
document.addEventListener('click',e=>{
 const a=e.target.closest?.('a');if(!a)return;const href=a.getAttribute('href')||'';
 if(href.includes('wa.me/'))leadEvent('whatsapp_click');
 else if(href.startsWith('tel:'))leadEvent('phone_click');
 else if(href.startsWith('mailto:'))leadEvent('email_click');
 else if(href.startsWith('contacto.html'))leadEvent('diagnostic_cta_click');
 else if(href.includes('.pdf'))leadEvent('portfolio_open');
});
const form=document.querySelector('#contact-form');
if(form){
 const value=new URLSearchParams(location.search).get('servicio');
 if(value&&[...form.elements.servicio.options].some(o=>o.value===value))form.elements.servicio.value=value;
 const sector=new URLSearchParams(location.search).get('sector');
 if(sector&&[...form.elements.sector.options].some(o=>o.value===sector))form.elements.sector.value=sector;
 const status=document.querySelector('#form-status'),submit=form.querySelector('button[type="submit"]'),intro=form.querySelector('.form-intro');
 let enabled=false,ready=false;
 submit.disabled=true;
 fetch('/api/lead',{headers:{Accept:'application/json'},cache:'no-store'}).then(r=>r.ok?r.json():null).then(data=>{enabled=data?.enabled===true}).catch(()=>{}).finally(()=>{
  ready=true;submit.disabled=false;
  if(!enabled){intro.textContent='Completa los datos para preparar tu solicitud por correo, o escríbenos por WhatsApp.';submit.firstChild.textContent='Preparar solicitud por correo ';}
 });
 form.addEventListener('submit',async e=>{
  e.preventDefault();if(!ready||!form.reportValidity())return;
  const data=new FormData(form),payload=Object.fromEntries(data.entries()),service=form.elements.servicio.value?form.elements.servicio.selectedOptions[0].textContent:'Consulta general',sectorName=form.elements.sector.value?form.elements.sector.selectedOptions[0].textContent:'No indicado';
  if(payload.website)return;
  leadEvent('diagnostic_form_attempt',{service:payload.servicio||'general'});
  if(!enabled){
   const subject='Solicitud de diagnóstico WORKCORP — '+service,body='Nombre y empresa: '+data.get('nombre')+'\nCorreo: '+data.get('email')+'\nTeléfono: '+(data.get('telefono')||'No indicado')+'\nSector: '+sectorName+'\nSolución: '+service+'\n\nProyecto:\n'+data.get('mensaje');
   status.textContent='Se abrirá tu aplicación de correo. Revisa y envía tu solicitud; todavía no hemos recibido tus datos.';
   leadEvent('diagnostic_email_draft',{service:payload.servicio||'general'});
   location.href='mailto:ventas@workcorpnicaragua.com?subject='+encodeURIComponent(subject)+'&body='+encodeURIComponent(body);return;
  }
  submit.disabled=true;status.textContent='Enviando solicitud…';
  try{
   const response=await fetch('/api/lead',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(payload)});
   const result=await response.json();if(!response.ok||result.ok!==true)throw new Error(result.error||'No se pudo enviar la solicitud.');
   leadEvent('diagnostic_form_success',{service:payload.servicio||'general'});form.reset();status.textContent='Recibimos tu solicitud. Nuestro equipo se pondrá en contacto contigo.';
  }catch(error){status.textContent=error.message||'No se pudo enviar la solicitud. Contáctanos por WhatsApp.';leadEvent('diagnostic_form_error');}
  finally{submit.disabled=false}
 });
}
// Expand anchored technical specifications for direct navigation from the portfolio.
function openServiceHash(){const id=location.hash.slice(1);if(!id)return;const target=document.getElementById(id);if(target?.matches('details.service-spec'))target.open=true}
openServiceHash();addEventListener('hashchange',openServiceHash);

// Conceptual infrastructure explorer. No simulated telemetry or invented metrics.
for(const studio of document.querySelectorAll('[data-engineering]')){
 const controls=[...studio.querySelectorAll('[data-system]')],layers=[...studio.querySelectorAll('[data-layer]')],panels=[...studio.querySelectorAll('.system-panel')];
 function activate(key){
  for(const button of controls)button.setAttribute('aria-pressed',String(button.dataset.system===key));
  for(const layer of layers)layer.classList.toggle('active',layer.dataset.layer===key);
  for(const panel of panels)panel.hidden=panel.id!=='system-panel-'+key;
  leadEvent('system_explorer_select',{service:key});
 }
 controls.forEach((button,i)=>{
  button.addEventListener('click',()=>activate(button.dataset.system));
  button.addEventListener('keydown',e=>{
   const offset={ArrowUp:-1,ArrowLeft:-1,ArrowDown:1,ArrowRight:1}[e.key];
   if(offset===undefined&&e.key!=='Home'&&e.key!=='End')return;
   e.preventDefault();const next=e.key==='Home'?0:e.key==='End'?controls.length-1:(i+offset+controls.length)%controls.length;
   controls[next].focus();activate(controls[next].dataset.system);
  });
 });
}

// One brief entry animation; no enduring autoplay or visible control.
const orbitGrid=document.querySelector('.orbit-grid');
if(orbitGrid&&!reduced.matches&&'IntersectionObserver' in window){
 const observer=new IntersectionObserver(entries=>{
  if(entries.some(e=>e.isIntersecting)&&!reduced.matches){
   orbitGrid.classList.add('orbit-visible');
   observer.disconnect();
  }
 },{threshold:.12});
 observer.observe(orbitGrid);
}


// The entire desktop logo strip is a discreet, keyboard-accessible pause/resume surface.
const brandWindow=document.querySelector('.brand-window'), brandMotion=document.querySelector('.brand-motion-surface');
if(brandWindow&&brandMotion){
 let inView=false, userPaused=false;
 const desktop=matchMedia('(min-width:651px)');
 const syncBrand=()=>{
  const canAnimate=desktop.matches&&!reduced.matches;
  brandWindow.classList.toggle('brand-running',canAnimate&&inView&&!userPaused&&!document.hidden);
  brandMotion.setAttribute('aria-pressed',String(userPaused));
  brandMotion.setAttribute('aria-label',userPaused?'Reanudar animación de marcas':'Pausar animación de marcas');
  brandMotion.title=userPaused?'Reanudar animación de marcas':'Pausar animación de marcas';
 };
 if('IntersectionObserver' in window){
  const observer=new IntersectionObserver(entries=>{inView=entries.some(e=>e.isIntersecting);syncBrand()},{threshold:.1});
  observer.observe(brandWindow);
 }else{inView=true}
 const toggleBrandMotion=()=>{userPaused=!userPaused;syncBrand()};
 brandMotion.addEventListener('click',toggleBrandMotion);
 // Pointer hit-testing belongs to individual logo tiles; the invisible button still handles keyboard activation.
 brandWindow.addEventListener('click',event=>{
  if(event.target!==brandMotion&&desktop.matches&&!reduced.matches)toggleBrandMotion();
 });
 reduced.addEventListener('change',syncBrand);
 desktop.addEventListener('change',syncBrand);
 document.addEventListener('visibilitychange',syncBrand);
 syncBrand();
}

// The desktop home navigation stays over the hero and gains a translucent surface on scroll.
if(document.querySelector('.hero')){
 const header=document.querySelector('.header');
 const syncHeader=()=>header?.classList.toggle('is-scrolled',window.scrollY>32);
 addEventListener('scroll',syncHeader,{passive:true});syncHeader();
}
