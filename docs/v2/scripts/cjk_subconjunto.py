"""Subconjunto da Noto Serif CJK TC Regular com os caracteres usados nas amostras, convertido de CFF para glyf (TrueType),
para o Chrome embutir como TrueType e não como Type 3. Fonte: /usr/share/fonts/opentype/noto/NotoSerifCJK-Regular.ttc (OFL 1.1)."""
import sys
from fontTools.ttLib import TTFont, TTCollection, newTable
from fontTools.subset import Subsetter, Options
from fontTools.pens.cu2quPen import Cu2QuPen
from fontTools.pens.ttGlyphPen import TTGlyphPen

texto = sys.argv[1]; saida = sys.argv[2]
col = TTCollection('/usr/share/fonts/opentype/noto/NotoSerifCJK-Regular.ttc')
f = None
for ft in col.fonts:
    nm = ft['name'].getDebugName(4) or ''
    if (ft['name'].getDebugName(6) or '') == 'NotoSerifCJKtc-Regular': f = ft; break
print('fonte:', f['name'].getDebugName(4))
opt = Options(); opt.layout_features = ['*']; opt.name_IDs = ['*']; opt.name_languages = ['*']; opt.notdef_outline = True
sub = Subsetter(opt); sub.populate(text=texto); sub.subset(f)
# CFF -> glyf (quadráticas)
gs = f.getGlyphSet(); ordem = f.getGlyphOrder()
glyf = newTable('glyf'); glyf.glyphOrder = ordem; glyf.glyphs = {}
for g in ordem:
    pen = TTGlyphPen(None)
    gs[g].draw(Cu2QuPen(pen, max_err=1.0, reverse_direction=True))
    glyf[g] = pen.glyph()
f['glyf'] = glyf; f['loca'] = newTable('loca')
del f['CFF ']
if 'VORG' in f: del f['VORG']
f['maxp'] = newTable('maxp'); m = f['maxp']
m.tableVersion = 0x00010000; m.numGlyphs = len(ordem)
for k in ('maxZones','maxTwilightPoints','maxStorage','maxFunctionDefs','maxInstructionDefs','maxStackElements','maxSizeOfInstructions','maxComponentElements'):
    setattr(m, k, 0)
m.maxZones = 1
for k in ('maxPoints','maxContours','maxCompositePoints','maxCompositeContours','maxComponentDepth'): setattr(m, k, 0)
f['head'].indexToLocFormat = 0; f['head'].glyphDataFormat = 0
f['post'].formatType = 2.0; f['post'].extraNames = []; f['post'].mapping = {}; f['post'].glyphOrder = ordem
f.sfntVersion = '\x00\x01\x00\x00'
# nome próprio do derivado (OFL: a Reserved Font Name da família é 'Source'; aqui o nome muda de todo modo)
for rec in f['name'].names:
    if rec.nameID in (1, 16): rec.string = 'BM Serif CJK TC'
    elif rec.nameID == 4: rec.string = 'BM Serif CJK TC Regular'
    elif rec.nameID == 6: rec.string = 'BMSerifCJKTC-Regular'
f.save(saida)
t = TTFont(saida); t['glyf']; print('ok', saida, len(t.getGlyphOrder()), 'glifos', sorted(t.keys()))
