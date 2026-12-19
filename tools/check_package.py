from pathlib import Path
import json,re,sys,nbformat,pymupdf
from PIL import Image,ImageDraw
root=Path(__file__).resolve().parents[1]
sys.stdout.reconfigure(encoding='utf-8')
notebook=nbformat.read(root/'colab/Data_Mining_Master_Colab.ipynb',as_version=4);nbformat.validate(notebook)
errors=[(i,o) for i,c in enumerate(notebook.cells) if c.cell_type=='code' for o in c.outputs if o.output_type=='error']
assert not errors,errors
code=[c for c in notebook.cells if c.cell_type=='code']
assert all(c.execution_count is not None for c in code)
for c in code:
    compile(c.source,'notebook','exec')
    lab=c.metadata['tags'][0]
    assert c.source.strip()==(root/'latex/code'/f'{lab}.py').read_text(encoding='utf-8').strip()
pdf=root/'pdf/Tong_on_Khai_pha_du_lieu_BMA4002.pdf'
doc=pymupdf.open(pdf)
log=(root/'latex/main.log').read_text(encoding='utf-8',errors='replace')
failures=[line for line in log.splitlines() if 'Overfull' in line or 'Missing character:' in line or ('Warning' in line and any(w in line for w in ['undefined','multiply','Rerun']))]
render=root/'validation/rendered';render.mkdir(exist_ok=True)
sheets=root/'validation/contact_sheets';sheets.mkdir(exist_ok=True)
outside=[];badchars=[];empty=[]
thumbs=[]
for index,page in enumerate(doc):
    pix=page.get_pixmap(matrix=pymupdf.Matrix(1.25,1.25),alpha=False)
    fname=render/f'page_{index+1:03d}.png';pix.save(fname)
    im=Image.open(fname).convert('RGB');im.thumbnail((240,340))
    thumb=Image.new('RGB',(260,370),'#e4e7eb');thumb.paste(im,((260-im.width)//2,5))
    ImageDraw.Draw(thumb).text((10,350),f'PDF page {index+1}',fill='black');thumbs.append(thumb)
    text=page.get_text()
    if len(text.strip())<15:empty.append(index+1)
    if '\ufffd' in text:badchars.append(index+1)
    for block in page.get_text('dict')['blocks']:
        if 'lines' not in block:continue
        for line in block['lines']:
            for span in line['spans']:
                x0,y0,x1,y1=span['bbox']
                if x0<35 or x1>page.rect.width-35 or y0<20 or y1>page.rect.height-20:
                    outside.append({'page':index+1,'bbox':span['bbox'],'text':span['text'][:130]})
for start in range(0,len(thumbs),16):
    canvas=Image.new('RGB',(1040,1480),'white')
    for offset,thumb in enumerate(thumbs[start:start+16]):canvas.paste(thumb,((offset%4)*260,(offset//4)*370))
    canvas.save(sheets/f'sheet_{start//16+1:02d}.jpg',quality=87)
report={'pdf_pages':len(doc),'chapters':sum(level==1 for level,title,page in doc.get_toc()),
 'notebook_code_cells':len(code),'notebook_total_cells':len(notebook.cells),'execution_errors':len(errors),
 'latex_problems':failures,'outside_page_safe_bounds':outside,'replacement_character_pages':badchars,'near_blank_pages':empty,
 'rendered_pages':len(thumbs),'contact_sheets':(len(thumbs)+15)//16}
(root/'validation/automated_checks.json').write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding='utf-8')
print(json.dumps(report,ensure_ascii=False,indent=2))
assert not failures,'Fix LaTeX warnings before handover'
assert not badchars
assert not outside
