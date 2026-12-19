from pathlib import Path
import shutil,subprocess,sys
root=Path(__file__).resolve().parents[1]
dest=root.parent/'github-release'
assert dest.resolve().parent==root.parent.resolve()
assert (dest/'.git').is_dir()
if subprocess.check_output(['git','status','--porcelain'],cwd=dest,text=True).strip():
    raise RuntimeError('Release checkout has changes; inspect before copying.')
allowed={'latex','colab','data','outputs','tools','validation','pdf'}
suffixes={'.aux','.log','.out','.toc','.lof','.lot','.fls','.fdb_latexmk','.pyc'}
count=0
for p in root.rglob('*'):
    if not p.is_file():continue
    rel=p.relative_to(root)
    if any(x in rel.parts for x in ['tmp','__pycache__','rendered','contact_sheets','.ipynb_checkpoints']):continue
    if len(rel.parts)>1 and rel.parts[0] not in allowed:continue
    if p.suffix in suffixes or p.name.endswith('_print.txt'):continue
    if rel.as_posix()=='latex/main.pdf' or p.name.startswith(('failed_','executed_zip','latex_pass_')):continue
    if p.name=='PROGRESS.md':continue
    target=dest/rel
    assert target.resolve().is_relative_to(dest.resolve())
    target.parent.mkdir(parents=True,exist_ok=True)
    if p.name=='source_inventory.csv':
        text=p.read_text(encoding='utf-8-sig').replace(str(root.parent.parent)+'\\','')
        target.write_text(text,encoding='utf-8-sig')
    else:shutil.copy2(p,target)
    count+=1
print('Exported files:',count,'to',dest)
