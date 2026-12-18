// Vercel Node function. No provider credentials or visitor details in browser code.
// Enable only after the sender domain and inbox are verified.
const services = new Set(['conectividad','infraestructura','energia','seguridad','incendios','entornos','otro','']);
const serviceNames={conectividad:'Conectividad',infraestructura:'Infraestructura crítica',energia:'Energía',seguridad:'Seguridad electrónica',incendios:'Protección contra incendios',entornos:'Entornos inteligentes',otro:'Otro / varios sistemas','':'Consulta general'};
const sectorNames={salud:'Salud',industria:'Industria',empresas:'Empresas e instituciones',otro:'Otro','':'No indicado'};
const recent=new Map();
function respond(res,status,data){res.setHeader('Cache-Control','no-store');res.status(status).json(data)}
function enabled(){return Boolean(process.env.RESEND_API_KEY&&process.env.LEAD_FROM_EMAIL&&process.env.LEAD_TO_EMAIL)}
module.exports=async function handler(req,res){
 if(req.method==='GET')return respond(res,200,{enabled:enabled()});
 if(req.method!=='POST'){res.setHeader('Allow','GET, POST');return respond(res,405,{error:'Método no permitido'})}
 if(!enabled())return respond(res,503,{error:'El envío directo aún no está habilitado'});
 // Reject cross-site requests; same-origin browser POST carries Origin.
 const origin=req.headers.origin,host=req.headers.host;
 if(!origin||!host||origin!=='https://'+host)return respond(res,403,{error:'Origen no permitido'});
 if(!String(req.headers['content-type']||'').startsWith('application/json'))return respond(res,415,{error:'Formato no permitido'});
 if(Number(req.headers['content-length']||0)>12000)return respond(res,413,{error:'Solicitud demasiado extensa'});
 let b=req.body;try{if(typeof b==='string')b=JSON.parse(b)}catch{return respond(res,400,{error:'Solicitud inválida'})}
 if(!b||typeof b!=='object'||Array.isArray(b))return respond(res,400,{error:'Solicitud inválida'});
 if(typeof b.website==='string'&&b.website.trim())return respond(res,400,{error:'Solicitud inválida'});
 function field(key,max){let x=b[key];return typeof x==='string'&&x.length<=max?x.trim():null}
 const nombre=field('nombre',120),email=field('email',180),telefono=field('telefono',40),servicio=field('servicio',60),mensaje=field('mensaje',2000),sector=b.sector===undefined?'':field('sector',40);
 if(!nombre||!email||!/^[^\s@\r\n]+@[^\s@\r\n]+\.[^\s@\r\n]+$/.test(email)||telefono===null||!services.has(servicio)||!Object.hasOwn(sectorNames,sector)||!mensaje)return respond(res,400,{error:'Revisa los datos de la solicitud.'});
 // Best-effort instance-local throttling; add durable rate limiting before public launch.
 const ip=String(req.headers['x-real-ip']||req.headers['x-forwarded-for']||'unknown').split(',')[0].trim();
 const now=Date.now();for(const [k,v] of recent)if(now-v>60000)recent.delete(k);
 if(recent.has(ip))return respond(res,429,{error:'Espera un minuto antes de volver a intentar.'});
 if(recent.size>=5000)return respond(res,429,{error:'Intenta nuevamente más tarde.'});recent.set(ip,now);
 try{
  const r=await fetch('https://api.resend.com/emails',{method:'POST',headers:{Authorization:'Bearer '+process.env.RESEND_API_KEY,'Content-Type':'application/json'},body:JSON.stringify({from:process.env.LEAD_FROM_EMAIL,to:[process.env.LEAD_TO_EMAIL],reply_to:email,subject:'Solicitud de diagnóstico WORKCORP — '+serviceNames[servicio],text:'Nombre/empresa: '+nombre+'\nCorreo: '+email+'\nTeléfono: '+(telefono||'No indicado')+'\nSector: '+sectorNames[sector]+'\nSolución: '+serviceNames[servicio]+'\n\nProyecto:\n'+mensaje}),signal:AbortSignal.timeout(10000)});
  if(!r.ok){recent.delete(ip);return respond(res,502,{error:'No fue posible enviar tu solicitud. Intenta de nuevo o contáctanos por WhatsApp.'})}
  return respond(res,200,{ok:true});
 }catch{recent.delete(ip);return respond(res,502,{error:'No fue posible enviar tu solicitud. Intenta de nuevo o contáctanos por WhatsApp.'})}
};
