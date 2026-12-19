from pathlib import Path
import json,re,csv,sys
import pymupdf
from PIL import Image,ImageDraw

sys.stdout.reconfigure(encoding='utf-8')
root=Path(__file__).resolve().parents[1];base=root/'short_guides'
reports=[]
for info in json.loads((base/'build_summary.json').read_text(encoding='utf-8')):
    doc=pymupdf.open(root/'pdf'/f'{info["stem"]}.pdf')
    directory=base/info['source']
    log=(directory/'main.log').read_text(encoding='utf-8',errors='replace')
    problems=[x for x in log.splitlines() if any(w in x for w in ['Overfull','Missing character','undefined','multiply defined']) or ('Warning' in x and 'Rerun' in x)]
    out=base/'validation'/info['source'];out.mkdir(exist_ok=True,parents=True)
    thumbnails=[];outside=[];empty=[]
    for i,page in enumerate(doc):
        pix=page.get_pixmap(matrix=pymupdf.Matrix(1.5,1.5),alpha=False)
        file=out/f'page_{i+1:02d}.png';pix.save(file)
        im=Image.open(file).convert('RGB');im.thumbnail((240,340))
        thumb=Image.new('RGB',(260,365),'#e8ebef');thumb.paste(im,((260-im.width)//2,3))
        ImageDraw.Draw(thumb).text((10,348),f'{i+1} / {len(doc)}',fill='black');thumbnails.append(thumb)
        text=page.get_text()
        if len(text.strip())<50:empty.append(i+1)
        assert '\ufffd' not in text
        assert '3104 f 0 c' not in text
        for block in page.get_text('dict')['blocks']:
            for line in block.get('lines',[]):
                for span in line['spans']:
                    x0,y0,x1,y1=span['bbox']
                    if x0<30 or x1>page.rect.width-30 or y0<13 or y1>page.rect.height-15:
                        outside.append({'page':i+1,'text':span['text'],'bbox':span['bbox']})
    for start in range(0,len(doc),16):
        sheet=Image.new('RGB',(1040,1460),'white')
        for j,im in enumerate(thumbnails[start:start+16]):sheet.paste(im,((j%4)*260,(j//4)*365))
        sheet.save(out/f'contact_{start//16+1:02d}.jpg',quality=88)
    headings=[x for x in doc.get_toc() if x[0]==2]
    report={**info,'pages':len(doc),'main_sections':sum(x[0]==1 for x in doc.get_toc()),'algorithm_subsections':len(headings),
       'latex_problems':problems,'outside_safe_page':outside,'near_blank_pages':empty,'rendered_pages':len(thumbnails)}
    reports.append(report)
    assert not problems,problems
    assert not outside,outside
    assert not empty,empty
    print(info['stem'],len(doc),'pages',len(headings),'subsections','checks passed')
(base/'validation/checks.json').write_text(json.dumps(reports,ensure_ascii=False,indent=2),encoding='utf-8')
# Đối chiếu toàn bộ 35 chủ đề của ma trận nguồn bản đầy đủ.
exam_sections=[2,3,3,4,4,5,6,7,7,7,8,8,8,9,10,9,10,11,11,11,11,11,13,12,14,14,15,15,15,15,16,17,17,17,18]
algo_sections=['2.1','7.1','7.1','7.1','7.1','2.2','2.4-2.5','2.6','2.6','2.7','3.1','3.2-3.3','3.3','4.1','4.2','3.4;4.4','4.3','4.8','4.7','4.5','4.6;4.9-4.10','7.2','4.11','4.12','5.1-5.2','5.3-5.4','5.5-5.6','5.7;5.10','5.8-5.9','5.10','6.1-6.4','6.5-6.6','6.7-6.9','7.3','Mục 2-6 theo API/LAB']
with (root/'coverage_matrix.csv').open(encoding='utf-8-sig',newline='') as f:rows=list(csv.DictReader(f))
assert len(rows)==len(exam_sections)==len(algo_sections)
with (base/'coverage_short_guides.csv').open('w',encoding='utf-8-sig',newline='') as f:
    fields=['topic','source','exam_section','algorithm_section','coverage']
    w=csv.DictWriter(f,fieldnames=fields);w.writeheader()
    for row,exam,algorithm in zip(rows,exam_sections,algo_sections):
        w.writerow({'topic':row['topic'],'source':row['source_pdf_pages_or_section'],'exam_section':exam,'algorithm_section':algorithm,'coverage':'Định nghĩa/nguyên lý và điều kiện đã tóm tắt; xem bản đầy đủ để có triển khai/chi tiết'})
