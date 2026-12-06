// Nomes de NPC por região de LotM, com nomes reais da época vitoriana: Loen (inglês) e Intis (francês).
// Nenhum nome de personagem da obra. Sorteio com crypto.getRandomValues.
export const NM={loen:{m:'Alfred Arthur Albert Benjamin Charles Edward Edmund Ernest Frederick George Henry Herbert Hugh James John Joseph Leonard Matthew Oliver Percival Reginald Richard Robert Samuel Stanley Thomas Walter William Wilfred Cecil',
 f:'Ada Agnes Alice Beatrice Charlotte Clara Dorothy Edith Eleanor Eliza Emily Florence Grace Harriet Ida Isabel Lilian Lucy Mabel Margaret Martha Mary Maud Nora Rose Ruth Sarah Victoria Violet Winifred',
 s:'Ashby Barnes Blackwood Bramwell Carter Cavendish Clarke Cooper Dawson Ellis Fletcher Foster Gardner Hale Hartley Holloway Jenkins Kemp Lambert Marlowe Mercer Norton Parker Pemberton Prescott Radcliffe Shaw Thornton Turner Whitlock'},
 intis:{m:'Alain André Antoine Auguste Bernard Charles Claude Émile Étienne Eugène Félix François Gaston Georges Gustave Henri Honoré Jacques Jules Laurent Louis Lucien Marcel Maurice Olivier Paul Philippe Pierre René Victor',
 f:'Adèle Amélie Anne Béatrice Camille Céline Clémence Colette Delphine Éloïse Élise Émilie Geneviève Hélène Henriette Isabelle Joséphine Juliette Léonie Louise Lucie Madeleine Marguerite Marie Mathilde Odette Pauline Simone Sophie Yvonne',
 s:'Arnaud Beaumont Bertin Blanchard Bonnet Chevalier Clément Dubois Durand Fontaine Fournier Garnier Girard Leclerc Lefèvre Marchand Mercier Moreau Morel Perrin Renard Roussel Rousseau Simon Vasseur Vidal Vincent Voisin Lacroix Dumont'}};
const _pick=a=>{const u=new Uint32Array(1);crypto.getRandomValues(u);return a[u[0]%a.length]};
export function npcName(reg,g){const R=NM[reg]||NM.loen,gg=g==='m'||g==='f'?g:_pick(['m','f']);return _pick(R[gg].split(' '))+' '+_pick(R.s.split(' '))}
