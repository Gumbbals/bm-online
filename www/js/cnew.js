// Item 601: configuração inicial da campanha numa tela só. No formulário de criar campanha, um bloco opcional com o
// Nível de partida, os Caminhos permitidos e o idioma da mesa; ao criar, isso vai para o convite (cfg, o mesmo que o
// painel do convite edita, item 64) e para a campanha. Livros e homebrews ficam para quando houver o fluxo de homebrews (556).
import {$,$$,esc,L,N,core,pathName} from './util.js';
export async function mount(el){const f=$('#fc',el);if(!f||$('#cnx',f))return;const pt=L==='pt';let SD;try{SD=(await core()).S}catch(e){return}
 const d=document.createElement('details');d.id='cnx';d.style.margin='8px 0';
 d.innerHTML=`<summary class="sm">${pt?'Configurar a mesa agora (opcional)':'Set up the table now (optional)'}</summary>
  <label class="sm" style="display:block;margin-top:8px">${pt?'Nível de partida das fichas':'Starting tier for sheets'} <select id="cnt"><option value="">${pt?'Livre':'Any'}</option>${Object.keys(SD.TIERS).map(k=>`<option value="${esc(k)}">${esc(N(k))}</option>`).join('')}</select></label>
  <label class="sm" style="display:block;margin-top:8px">${pt?'Idioma da mesa':'Table language'} <select id="cnl"><option value="">—</option><option value="pt">Português</option><option value="en">English</option><option value="pt,en">${pt?'Os dois':'Both'}</option></select></label>
  <fieldset style="margin-top:8px"><legend class="sm">${pt?'Caminhos permitidos (nenhum marcado = todos)':'Allowed Pathways (none ticked = all)'}</legend><div style="columns:2 12em">${SD.P.map(p=>`<label class="sm" style="display:block"><input type="checkbox" data-cnp="${esc(p[0])}"> ${esc(pathName(p[0]))}</label>`).join('')}</div></fieldset>`;
 const btn=f.querySelector('button[type=submit],button:not([type])');(btn||f.lastElementChild).before(d)}
export async function apply(el,store,id){const f=$('#fc',el);if(!f)return;const tier=($('#cnt',f)||{}).value||'',lang=($('#cnl',f)||{}).value||'',paths=$$('[data-cnp]:checked',f).map(x=>x.dataset.cnp);
 if(!tier&&!lang&&!paths.length)return;const P={};if(tier)P.tier=tier;if(paths.length)P.paths=paths;if(lang)P.lang=lang;
 try{await store.updateCampaign(id,P)}catch(e){console.warn(e)}
 if(tier||paths.length){try{const C=await store.getCampaign(id);if(C&&C.code)await store.setInvite(C.code,{cfg:{tier,paths}})}catch(e){console.warn(e)}}}
