{
const $=s=>document.querySelector(s);
const SELIC=.1375,D=.10,ESC=.20,IPVA=.04;
const faixas=[['Até 25 mil',20000],['26–35 mil',30000],['36–50 mil',43000],['51–70 mil',60000],['71–100 mil',85000],['+100 mil',150000]];
const marcas=[3,6,12,18,24];
let V=60000,T=12;
const brl=x=>'R$ '+Math.round(x).toLocaleString('pt-BR');
const ir=m=>m<=6?.225:m<12?.20:m<=24?.175:.15;
const pos=m=>(m-3)/21, left=m=>`calc(14px + (100% - 28px) * ${pos(m)})`;
$('#fx').innerHTML=faixas.map(([l,v])=>`<button type="button" data-v="${v}" aria-pressed="${v===V}">${l}</button>`).join('');
$('#tks').innerHTML=marcas.map(m=>`<button type="button" class="tk" data-m="${m}" style="left:${left(m)}">${m}m</button>`).join('');
$('#fx').addEventListener('click',e=>{const b=e.target.closest('button');if(!b)return;V=+b.dataset.v;document.querySelectorAll('#fx button').forEach(x=>x.setAttribute('aria-pressed',x===b));calc()});
$('#tks').addEventListener('click',e=>{const b=e.target.closest('button');if(!b)return;T=+b.dataset.m;$('#t').value=T;calc()});
$('#t').addEventListener('input',e=>{T=+e.target.value;calc()});
let cur=0,raf=0;
function count(to){cancelAnimationFrame(raf);const f=cur,t0=performance.now();const step=n=>{let k=Math.min(1,(n-t0)/650);k=1-Math.pow(1-k,3);cur=f+(to-f)*k;$('#perda').textContent='R$ −'+Math.round(cur).toLocaleString('pt-BR');if(k<1)raf=requestAnimationFrame(step)};raf=requestAnimationFrame(step)}
function calc(){
  const p=1-Math.pow(1-D,T/12),perda=V*p,rend=V*(Math.pow(1+SELIC,T/12)-1)*(1-ir(T));
  $('#bub').style.left=left(T);$('#bub').textContent=T+' meses';
  $('#fill').style.width=`calc((100% - 28px) * ${pos(T)})`;
  $('#leg').textContent=`de desvalorização em ${T} meses parado`;
  $('#rend').textContent=brl(rend);if(document.getElementById('g-tot'))gUpd();
  if(matchMedia('(prefers-reduced-motion:reduce)').matches){cur=perda;$('#perda').textContent='R$ −'+Math.round(perda).toLocaleString('pt-BR')}else count(perda);
}
calc();

const gch=[...document.querySelectorAll('#gchips>div')];let gd=1,gacc=0,gk=0;
function gUpd(){const dep=V*D,ip=V*IPVA;document.querySelectorAll('[data-v=dep]').forEach(x=>x.innerHTML=brl(dep)+'<i>/ano</i>');document.querySelectorAll('[data-v=ipva]').forEach(x=>x.innerHTML=brl(ip)+'<i>/ano</i>');$('#g-tot').textContent=brl(dep+ip);$('#ip-hoje').textContent=brl(V);$('#ip-ano').textContent=brl(V*(1-D))}
function gTick(){const daily=(V*D+V*IPVA)/365;gd=gd>=365?1:gd+1;gacc=gd===1?daily:gacc+daily;$('#dia').textContent='Dia '+gd;$('#pm').textContent='R$ '+Math.round(gacc).toLocaleString('pt-BR');
const night=gd%2===0;$('#skyfill').setAttribute('fill',night?'#1d2a44':'#FFE32F');$('#sun').setAttribute('cx',night?400:240);$('#sun').setAttribute('fill',night?'#d9d9d9':'#fff');$('#lamp').style.opacity=night?.35:1;
$('#pmled').setAttribute('opacity',gd%2?1:.3);gk=(gk+1)%gch.length;gch.forEach((c,i)=>c.classList.toggle('on',i===gk));document.querySelectorAll('.fc').forEach(c=>c.classList.toggle('on',+c.dataset.i===gk))}
gUpd();
if(!matchMedia('(prefers-reduced-motion:reduce)').matches){setInterval(gTick,700)}else{gd=364;gTick()}

const ipPts=[];{const x0=40,x1=570,y0=40,y1=200;for(let m=0;m<=12;m++){const x=x0+(x1-x0)*m/12,y=y0+(y1-y0)*(1-Math.pow(1-D,m/12))/D;if(m){const px=ipPts[ipPts.length-1];ipPts.push([x,px[1]]);}ipPts.push([x,y])}}
function ipDraw(){const d='M'+ipPts.map(p=>p.join(' ')).join('L');$('#ip-line').setAttribute('d',d);$('#ip-area').setAttribute('d',d+'L570 230L40 230Z')}
const ipLen=[0];for(let i=1;i<ipPts.length;i++){const a=ipPts[i-1],b=ipPts[i];ipLen.push(ipLen[i-1]+Math.hypot(b[0]-a[0],b[1]-a[1]))}
function ipAt(f){const L=ipLen[ipLen.length-1]*f;let i=1;while(i<ipLen.length-1&&ipLen[i]<L)i++;const a=ipPts[i-1],b=ipPts[i],k=(L-ipLen[i-1])/((ipLen[i]-ipLen[i-1])||1);return[a[0]+(b[0]-a[0])*k,a[1]+(b[1]-a[1])*k]}
const reduce=matchMedia('(prefers-reduced-motion:reduce)').matches;
let ip0=performance.now();function ipLoop(n){const f=reduce?1:Math.min(1,((n-ip0)/7000)%1.15);const p=ipAt(Math.min(1,f));$('#ip-car').setAttribute('transform',`translate(${p[0]} ${p[1]-2})`);if(!reduce)requestAnimationFrame(ipLoop)}
ipDraw();requestAnimationFrame(ipLoop);
const a1=$('#a1'),plate='ABC1D23';
function a1Run(){if(reduce){a1.className='anim a1 lit val-on ok-on';$('#a1p').textContent='ABC-1D23';return}
 a1.className='anim a1';$('#a1p').textContent='_';$('#a1v').textContent=brl(V*0.975);
 setTimeout(()=>a1.classList.add('lit'),500);
 for(let i=1;i<=7;i++)setTimeout(()=>{const s=plate.slice(0,i);$('#a1p').textContent=(s.length>3?s.slice(0,3)+'-'+s.slice(3):s)+(i<7?'_':'')},900+i*230);
 setTimeout(()=>a1.classList.add('val-on'),2800);setTimeout(()=>a1.classList.add('ok-on'),3500);setTimeout(()=>a1.classList.add('ok-press'),4400);setTimeout(()=>a1.classList.remove('ok-press'),4700)}
a1Run();if(!reduce)setInterval(a1Run,6500);
const a3=$('#a3');if(reduce)a3.classList.add('closed');else setInterval(()=>a3.classList.toggle('closed'),1800);

{const sc=document.querySelector('.scn');if(reduce||!('IntersectionObserver' in window))sc.classList.add('in');else new IntersectionObserver((en,o)=>{if(en[0].isIntersecting){sc.classList.add('in');o.disconnect()}},{threshold:.35}).observe(sc)}

let RV=58500,RM=12;
function rsDraw(){const p=1-Math.pow(1-D,RM/12);$('#rag').style.transform=`rotate(${-90+180*Math.min(1,p/ESC)}deg)`;$('#rs-p').textContent='R$ −'+Math.round(RV*p).toLocaleString('pt-BR');document.querySelectorAll('#rs-tabs button').forEach(b=>b.setAttribute('aria-pressed',+b.dataset.m===RM))}
function rsOpen(pl,km){$('#rs-pl').textContent=pl;$('#rs-km').textContent=km?km+' km':'';$('#rs-v').textContent=brl(RV);$('#rs').classList.add('on');$('#rag').style.transform='rotate(-90deg)';setTimeout(rsDraw,120);$('#rs-x').focus()}
$('#rs-tabs').addEventListener('click',e=>{const b=e.target.closest('button');if(!b)return;RM=+b.dataset.m;rsDraw()});
const rsClose=()=>$('#rs').classList.remove('on');$('#rs-x').addEventListener('click',rsClose);$('#rs').addEventListener('click',e=>{if(e.target.id==='rs')rsClose()});addEventListener('keydown',e=>{if(e.key==='Escape')rsClose()});
const ben=[['Parceiros Platinum','BV, Santander, C6, Bradesco e Porto aprovam o financiamento do comprador.','M12 2.5l8 3.5v6c0 5-3.5 8.5-8 9.5-4.5-1-8-4.5-8-9.5V6l8-3.5zM9 12l2 2 4-4'],
['Certificado de garantia','Laudo cautelar e raio-x completo do carro antes da venda.','M14 3H7a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2V8l-5-5zM14 3v5h5M9 13h6M9 17h4'],
['Comprador verificado','Biometria validada e financiamento pré-aprovado. Nada de visita furada.','M12 4a4 4 0 1 1 0 8 4 4 0 0 1 0-8zM4 21a8 8 0 0 1 16 0'],
['Pagamento confirmado','Você só transfere o carro depois de confirmar o dinheiro na conta.','M2.5 6h19v12h-19zM12 9.5a2.5 2.5 0 1 1 0 5 2.5 2.5 0 0 1 0-5z'],
['Cartório e pós-venda','Contrato, transferência e Detran acompanhados pela Amper.','M5 12.5l4.5 4.5L19 7.5'],
['Dados protegidos','Seus dados tratados conforme a LGPD. Sem spam.','M4.5 10.5h15v10h-15zM8 10.5V7.5a4 4 0 0 1 8 0v3']];
$('#ben').innerHTML=ben.map(([t,d,p])=>`<div class="card"><div class="ic"><svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="${p}"/></svg></div><h3>${t}</h3><p>${d}</p></div>`).join('');
const fmt=v=>{v=v.toUpperCase().replace(/[^A-Z0-9]/g,'').slice(0,7);return v.length>3?v.slice(0,3)+'-'+v.slice(3):v};
const ok=v=>/^[A-Z]{3}[0-9][A-Z0-9][0-9]{2}$/.test(v.replace('-',''));
function wire(form,input,msg,base){
  input.addEventListener('input',()=>{input.value=fmt(input.value);const r=input.value.replace('-','');msg.style.color='';msg.textContent=r.length<7?base:ok(input.value)?'Placa válida. É só continuar.':'Confira a placa: use ABC1D23 ou ABC1234.';if(r.length===7)msg.style.color=ok(input.value)?'#6EE7B7':'#FCA5A5'});
  form.addEventListener('submit',e=>{e.preventDefault();if(!ok(input.value)){msg.style.color='#FCA5A5';msg.textContent='Digite a placa completa para continuar.';input.focus();return}msg.textContent='';rsOpen(input.value,form.querySelector('.km')?form.querySelector('.km').value:'')});
}
wire($('#qe'),$('#placa'),$('#msg'),'A gente identifica marca, modelo e ano pela placa.');
wire($('#qe2'),$('#placa2'),$('#msg2'),'');
wire($('#qe3'),$('#placa3'),$('#msg3'),'');
const sb=$('#sb');
const show=()=>{const r=$('#qe').getBoundingClientRect();const f=document.activeElement&&sb.contains(document.activeElement);sb.classList.toggle('on',f||r.bottom<0)};
addEventListener('scroll',show,{passive:true});addEventListener('resize',show);show();
const kmf=e=>{const d=e.target.value.replace(/\D/g,'').slice(0,7);e.target.value=d?Number(d).toLocaleString('pt-BR'):''};
['#km','#km3'].forEach(s=>$(s).addEventListener('input',kmf));
}
