from pathlib import Path
import csv, json, re, runpy, sys
import numpy as np
import pymupdf
from PIL import Image, ImageDraw

sys.stdout.reconfigure(encoding='utf-8')
ROOT=Path(__file__).resolve().parents[1]
BASE=ROOT/'condensed_guide'; VALID=BASE/'validation'
VALID.mkdir(parents=True,exist_ok=True)
checks=[]
def check(name,actual,expected,tol=1e-6):
    ok=bool(np.allclose(actual,expected,atol=tol,rtol=tol))
    checks.append({'name':name,'actual':np.asarray(actual).tolist(),'expected':np.asarray(expected).tolist(),'passed':ok})
    assert ok,(name,actual,expected)

# Independent arithmetic from the data and model definitions printed in the text.
H=lambda p:-sum(q*np.log2(q) for q in p if q>0)
check('conditional Bayes 1 percent',.009/(.009+.0495),.153846153846)
check('Bayes new prior',.09/(.09+.045),2/3)
check('sample variance',np.var([1,2,3,8],ddof=1),29/3)
check('mean imputation observed variance',np.var([10,20,30]),200/3)
check('mean imputation new variance',np.var([10,20,20,30]),50)
check('MinMax outside train bounds',(25-10)/(20-10),1.5)
check('group weighted average',np.average([150,900],weights=[2,1]),400)
check('Gower',np.mean([20/40,1]),.75)
check('binary matching',2/4,.5);check('Jaccard',1/3,1/3)
check('entropy P',H([.5,.5]),1)
check('cross entropy',-np.dot([.5,.5],np.log2([.9,.1])),1.736965594)
check('Clayton theta 2',2**(-.5),.707106781187)
check('Gumbel theta 2',2-np.sqrt(2),.585786437627)
X=np.c_[np.ones(3),[1,2,3]];y=np.array([2,4,6]);w=.1*(X.T@y)/3
check('GD first weights',w,[.4,14/15])
check('GD new loss',np.mean((X@w-y)**2)/2,1.88148148)
xc=np.array([[-1,-1],[0,0],[1,1]],float)
eigval,eigvec=np.linalg.eigh(xc.T@xc/2)
check('PCA eigenvalues',eigval,[0,2])
check('PCA exact reconstruction',xc@eigvec[:,1:]@eigvec[:,1:].T,xc)
check('basket lift',(3/4)/(4/5),.9375)
check('basket leverage',3/5-(4/5)**2,-.04)
check('lift after adding empty baskets',(3/4)/(4/105),19.6875)
check('tree A Gini improvement',.5-(1-.75**2-.25**2),.125)
check('tree A entropy gain',1-H([.75,.25]),.188721875541)
check('tree B Gini improvement',.5-.75*(1-(1/3)**2-(2/3)**2),1/6)
check('Bernoulli posterior',.5*.6*.8/(.5*.6*.8+.5*.2*.4),6/7)
check('Bayes net joint',.4*.75*.5+.6*.25*.2,.18)
check('Bayes net posterior',.15/.18,5/6)
new_p=1/(1+np.exp(-(np.tanh(.1)+.05)))
check('backprop new probability',new_p,.537347308112)
check('backprop new BCE',-np.log(new_p),.621110637269)
check('AdaBoost coefficient',.5*np.log(3),.549306144334)
ols=np.linalg.lstsq(np.c_[np.ones(3),[1,2,3]],np.array([1,2,2]),rcond=None)[0]
pred=np.c_[np.ones(3),[1,2,3]]@ols;err=np.array([1,2,2])-pred
check('OLS coefficients',ols,[2/3,.5]);check('OLS MAE',abs(err).mean(),2/9)
check('OLS RMSE',np.sqrt(np.mean(err**2)),np.sqrt(1/18))
check('OLS R2',1-(err@err)/np.sum((np.array([1,2,2])-5/3)**2),.75)
check('regression baseline MAE',np.mean([50,300]),175)
check('regression baseline RMSE',np.sqrt(np.mean([50**2,300**2])),215.058131676)
check('F1 confusion',16/(16+2+4),8/11)
check('balanced accuracy',(8/12+86/88)/2,.821969696970)
points=np.array([[0,0],[0,2],[2,0],[8,8],[8,10],[10,8]])
centers=np.vstack([points[:3].mean(0),points[3:].mean(0)])
check('kmeans new centers',centers,[[2/3,2/3],[26/3,26/3]])
check('kmeans SSE',sum(np.sum((points[i]-centers[i//3])**2) for i in range(6)),32/3)
check('PAM new cost',sum(min(abs(x-2),abs(x-10)) for x in [0,2,3,9,10]),4)
x=np.array([-2.,-1,1,2]);r=1/(1+np.exp(2*x));mu=(r*x).sum()/r.sum()
check('EM new mean',mu,-1.344825,tol=6e-7)
check('EM new variance',(r*(x-mu)**2).sum()/r.sum(),.691447,tol=6e-7)
check('fuzzy m2 membership',1/(1+(1/2)**2),.8)
check('CF radius squared',8/2-np.dot([1,1],[1,1]),2)
check('LOF example',np.mean([2/1,2/1]),2)
check('time lag rolling',np.convolve([10,12,14,16],np.ones(2)/2,'valid'),[11,13,15])
check('essay support',3/6,.5);check('essay confidence',3/4,.75)
check('essay lift',(3/4)/(4/6),1.125)
check('essay tree entropy gain',H([2/3,1/3])*.5,.459147917027)
check('essay tree Gini gain',4/9-(3/6)*(4/9),2/9)
from audit_condensed_review_math import run_checks
run_checks(check)
(VALID/'math_checks.json').write_text(json.dumps(checks,ensure_ascii=False,indent=2),encoding='utf-8')

# Run each exact printed block independently, including its imports.
executed=[]
for f in sorted((BASE/'code').glob('[0-9][0-9]_*.py')):
    ns=runpy.run_path(str(f))
    if 'pipeline' in f.name:
        check('pipeline split rows',len(ns['X_train'])+len(ns['X_test']),178)
        assert ns['search'].best_estimator_.named_steps['simpleimputer'].statistics_.shape==(13,)
        assert np.isfinite(ns['test_f1']) and 0<=ns['test_f1']<=1
        executed.append({'file':f.name,'passed':True,'cv_macro_f1':ns['search'].best_score_,'test_macro_f1':ns['test_f1']})
    else: executed.append({'file':f.name,'passed':True})
(VALID/'code_execution.json').write_text(json.dumps(executed,indent=2),encoding='utf-8')
(VALID/'math_checks.json').write_text(json.dumps(checks,ensure_ascii=False,indent=2),encoding='utf-8')

pdf=ROOT/'pdf/Tong_on_co_dong_day_du_BMA4002_Ra_soat_v2.pdf'
doc=pymupdf.open(pdf)
log=(BASE/'latex/main.log').read_text(encoding='utf-8',errors='replace')
issues=[line for line in log.splitlines() if any(w in line for w in ['Overfull','Missing character','undefined','multiply defined']) or ('Warning' in line and 'Rerun' in line)]
outside=[];near_blank=[];invalid_links=[];thumbnails=[];unembedded=set()
render=VALID/'pages';render.mkdir(exist_ok=True)
for i,page in enumerate(doc):
    text=page.get_text()
    assert '\ufffd' not in text,(i+1,'replacement character')
    if len(text.strip())<50:near_blank.append(i+1)
    for block in page.get_text('dict')['blocks']:
        for line in block.get('lines',[]):
            for span in line['spans']:
                x0,y0,x1,y1=span['bbox']
                if x0<35 or x1>page.rect.width-35 or y0<13 or y1>page.rect.height-15:
                    outside.append({'page':i+1,'text':span['text'],'bbox':span['bbox']})
    for link in page.get_links():
        if link.get('kind')==pymupdf.LINK_GOTO and not 0<=link.get('page',-1)<len(doc):invalid_links.append(i+1)
    for font in page.get_fonts():
        if font[1] not in ('n/a','') and not doc.extract_font(font[0])[3]:unembedded.add(str(font))
    file=render/f'page_{i+1:02d}.png'
    page.get_pixmap(matrix=pymupdf.Matrix(1.4,1.4),alpha=False).save(file)
    im=Image.open(file).convert('RGB');im.thumbnail((250,354))
    thumb=Image.new('RGB',(270,380),'#e8ebef');thumb.paste(im,((270-im.width)//2,3))
    ImageDraw.Draw(thumb).text((10,360),f'{i+1} / {len(doc)}',fill='black');thumbnails.append(thumb)
for start in range(0,len(doc),16):
    sheet=Image.new('RGB',(1080,1520),'white')
    for j,im in enumerate(thumbnails[start:start+16]):sheet.paste(im,((j%4)*270,(j//4)*380))
    sheet.save(VALID/f'contact_{start//16+1:02d}.jpg',quality=90)
toc=doc.get_toc(); numbered=[x for x in toc if x[0]==1 and x[1]!='Cách dùng bản ôn tập hợp nhất']
main_start=numbered[0][2]-1
page_number_problems=[]
for i in range(main_start,len(doc)):
    page=doc[i]
    footer=[span['text'] for block in page.get_text('dict')['blocks'] for line in block.get('lines',[]) for span in line['spans']
            if span['bbox'][1]>page.rect.height-42 and span['bbox'][0]>page.rect.width*.40 and span['bbox'][2]<page.rect.width*.60]
    if ''.join(footer).strip()!=str(i-main_start+1):page_number_problems.append({'pdf_page':i+1,'footer':footer})
with (BASE/'coverage.csv').open(encoding='utf-8-sig',newline='') as f:coverage=list(csv.DictReader(f))
assert len(coverage)==35 and len(numbered)==19
assert len(executed)==3
md=(BASE/'combined.md').read_text(encoding='utf-8')
assert len(re.findall(r'\*\*Câu \d+\.',md))==12
assert md.count('## Tự luận ')==3
assert md.count('**Đáp án ')==12
audit=json.loads((VALID/'source_audit_summary.json').read_text(encoding='utf-8'))
assert audit['slide_pages']==276 and audit['book_main_theory_sections']==70
assert not audit['course_topics_unmapped']
report={'pages':len(doc),'chapters':19,'bookmarks':len(toc),'coverage_topics':35,
        'multiple_choice_questions':12,'essay_questions':3,'printed_code_examples_executed':3,
        'source_slide_pages_reviewed':276,'book_main_theory_sections_mapped':70,
        'math_checks':len(checks),'rendered_pages':len(thumbnails),'latex_problems':issues,
        'outside_safe_page':outside,'near_blank_pages':near_blank,'invalid_internal_links':invalid_links,
        'page_number_problems':page_number_problems,
        'fonts_without_embedded_data':list(unembedded),'toc':toc}
(VALID/'checks.json').write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding='utf-8')
assert not issues,issues
assert not outside,outside
assert not near_blank,near_blank
assert not invalid_links,invalid_links
assert not page_number_problems,page_number_problems
assert not unembedded,unembedded
print(json.dumps({k:v for k,v in report.items() if k!='toc'},ensure_ascii=False,indent=2))
