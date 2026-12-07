// Itens 855 e 727: campanha de exemplo para o Mestre conhecer e treinar o painel sem mexer numa mesa de verdade.
// É uma campanha comum, marcada como exemplo no nome; dá para apagar na Zona de perigo quando quiser.
import {L} from './util.js';
const TX=()=>L==='pt'?{
 n:'Exemplo: Noites de Tingen',d:'Campanha de exemplo para conhecer o painel do Mestre. Pode mexer à vontade e apagar quando quiser.',
 no:'Sessão de teste: experimente marcar a próxima sessão, escrever um resumo, adicionar ameaças e mandar algo para uma ficha.',
 rc:'Os investigadores chegaram a Tingen numa noite de névoa e ouviram falar de um diário que ninguém consegue ler até o fim.',
 w:[['Tingen','Cidade do Reino de Loen onde a campanha começa.\n\nVeja também [[Pistas]] e [[Como usar esta wiki]].'],
  ['Pistas','- Um diário com páginas em branco que mudam de lugar.\n- Um bilhete sem assinatura deixado na pensão.\n\nO Mestre pode deixar páginas só para ele e revelar depois.'],
  ['Como usar esta wiki','Escreva [[Título]] para ligar uma página a outra. Só o Mestre escreve aqui; todos da mesa leem.']],
 pq:'Próxima sessão: qual dia?',po:['Sexta à noite','Sábado à tarde','Domingo à tarde'],
 jr:'Bem-vindos! Este é o Diário da mesa: qualquer jogador escreve aqui o que aconteceu.'}
:{n:'Example: Tingen Nights',d:'Example campaign to get to know the GM panel. Change anything you like and delete it whenever you want.',
 no:'Test session: try scheduling the next session, writing a recap, adding threats and sending something to a sheet.',
 rc:'The investigators reached Tingen on a foggy night and heard about a diary nobody can read to the end.',
 w:[['Tingen','City in the Loen Kingdom where the campaign begins.\n\nSee also [[Clues]] and [[How to use this wiki]].'],
  ['Clues','- A diary whose blank pages move around.\n- An unsigned note left at the boarding house.\n\nThe GM can keep pages to themselves and reveal them later.'],
  ['How to use this wiki','Write [[Title]] to link one page to another. Only the GM writes here; everyone at the table reads.']],
 pq:'Next session: which day?',po:['Friday night','Saturday afternoon','Sunday afternoon'],
 jr:'Welcome! This is the table journal: any player writes here what happened.'};
export async function demoCampaign(store){const x=TX();const id=await store.createCampaign(x.n,x.d);const now=Date.now();
 // a próxima sessão fica marcada para daqui a uma semana, às 20h
 const nx=new Date(now+7*864e5);nx.setHours(20,0,0,0);
 await store.updateCampaign(id,{notice:x.no,recap:x.rc,next:nx.getTime(),demo:true,wiki:x.w.map(([t,tx],i)=>({id:'ex'+i,t,x:tx,at:now}))});
 try{await store.addPoll(id,x.pq,x.po)}catch(e){console.warn(e)}
 try{await store.addJournal(id,x.jr,'')}catch(e){console.warn(e)}
 return id}
