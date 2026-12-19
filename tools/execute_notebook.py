from pathlib import Path
import os,sys,time,json,nbformat,traceback
from nbclient import NotebookClient
root=Path(__file__).resolve().parents[1]
mode=sys.argv[1] if len(sys.argv)>1 else 'local'
os.environ['DM_DATA_MODE']=mode
os.environ['DM_DATA_ROOT']=str(root.parent/'Data-Mining-with-Python')
os.environ['DM_OUTPUT']=str(root/'outputs')
os.environ['MPLBACKEND']='module://matplotlib_inline.backend_inline'
if mode=='zip':os.environ['DM_DATA_ZIP']=str(root/'data/Data_Mining_Data.zip')
path=root/'colab/Data_Mining_Master_Colab.ipynb'
nb=nbformat.read(path,as_version=4)
start=time.perf_counter()
work=root/'tmp'/f'clean_{mode}_{int(time.time())}'
work.mkdir(parents=True,exist_ok=True)
def cell_done(cell,cell_index,**kw):
    if cell.cell_type=='code':print('executed',cell_index,cell.metadata.get('tags'),flush=True)
try:
    client=NotebookClient(nb,timeout=1200,kernel_name='python3',resources={'metadata':{'path':str(work)}},on_cell_executed=cell_done)
    client.execute()
except Exception:
    nbformat.write(nb,root/f'validation/failed_{mode}.ipynb')
    raise
nbformat.write(nb,path if mode in ['github','local'] else root/f'validation/executed_{mode}.ipynb')
report={'mode':mode,'seconds':time.perf_counter()-start,'code_cells':sum(c.cell_type=='code' for c in nb.cells),
 'executed':sum(c.cell_type=='code' and c.execution_count is not None for c in nb.cells),
 'errors':[o for c in nb.cells if c.cell_type=='code' for o in c.outputs if o.output_type=='error']}
(root/f'validation/execution_{mode}.json').write_text(json.dumps(report,indent=2),encoding='utf-8')
print(report,flush=True)
