import sys, subprocess, importlib.util, os, time, json, zipfile, io, urllib.request
from pathlib import Path
from datetime import datetime, timezone
requirements = {'numpy':'numpy>=2.0,<3', 'pandas':'pandas>=2.2,<4',
 'matplotlib':'matplotlib>=3.8,<4', 'seaborn':'seaborn>=0.13,<0.14',
 'scipy':'scipy>=1.13,<2', 'sklearn':'scikit-learn>=1.6,<1.9',
 'mlxtend':'mlxtend==0.23.4', 'openpyxl':'openpyxl>=3.1,<4',
 'networkx':'networkx>=3.3,<4'}
missing=[v for k,v in requirements.items() if importlib.util.find_spec(k) is None]
from importlib.metadata import version as package_version
if importlib.util.find_spec('sklearn') is not None:
    sklearn_release=tuple(int(x) for x in package_version('scikit-learn').split('.')[:2])
    if sklearn_release<(1,6):missing.append(requirements['sklearn'])
if missing:
    subprocess.check_call([sys.executable,'-m','pip','install',*missing])
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import scipy, sklearn, mlxtend, networkx as nx
from IPython.display import display
SEED=42
rng=np.random.default_rng(SEED)
MODE=os.environ.get('DM_MODE','standard')
DATA_MODE=os.environ.get('DM_DATA_MODE','github')
COMMIT='3104f0c26666586356e4dbb5943be734c251c5c6'
OUT=Path(os.environ.get('DM_OUTPUT','outputs')).resolve()
for name in ['figures','tables']:(OUT/name).mkdir(parents=True,exist_ok=True)
started=time.perf_counter()
def safe_extract(z, destination):
    destination=Path(destination).resolve()
    for member in z.infolist():
        dest=(destination/member.filename).resolve()
        if not dest.is_relative_to(destination):
            raise ValueError('ZIP chứa đường dẫn ngoài thư mục đích')
    z.extractall(destination)
if DATA_MODE=='local':
    DATA_ROOT=Path(os.environ['DM_DATA_ROOT']).resolve()
elif DATA_MODE=='github':
    base=Path('dm_public_snapshot').resolve()
    DATA_ROOT=base/f'Data-Mining-with-Python-{COMMIT}'
    if not DATA_ROOT.exists():
        url=f'https://codeload.github.com/diwucub/Data-Mining-with-Python/zip/{COMMIT}'
        with urllib.request.urlopen(url,timeout=120) as response:
            blob=response.read()
        with zipfile.ZipFile(io.BytesIO(blob)) as archive:safe_extract(archive,base)
elif DATA_MODE=='zip':
    filename=os.environ.get('DM_DATA_ZIP')
    if filename is None:
        from google.colab import files
        uploaded=files.upload()
        if len(uploaded)!=1:raise ValueError('Chọn đúng một ZIP dữ liệu')
        filename=next(iter(uploaded))
    dest=Path('dm_uploaded_data').resolve()
    with zipfile.ZipFile(filename) as archive:safe_extract(archive,dest)
    candidates=[dest]+[p for p in dest.rglob('*') if p.is_dir() and p.name!='__MACOSX']
    matches=[p for p in candidates if (p/'02 Data Manipulation/spamdata.csv').exists()]
    if len(matches)!=1:raise ValueError('ZIP phải có đúng một gốc dữ liệu repository')
    DATA_ROOT=matches[0]
elif DATA_MODE=='drive':
    from google.colab import drive
    drive.mount('/content/drive')
    DATA_ROOT=Path('/content/drive/MyDrive/Data-Mining-with-Python')
else:raise ValueError('DATA_MODE không hợp lệ')
def load(rel,columns=None):
    path=DATA_ROOT/rel
    if not path.is_file():raise FileNotFoundError(f'Thiếu dữ liệu: {path}')
    df=pd.read_excel(path) if path.suffix=='.xlsx' else pd.read_csv(path)
    if columns is not None and not set(columns)<=set(df):raise ValueError(f'Sai schema: {rel}')
    print(rel,df.shape)
    return df
def table(df,name):
    df.to_csv(OUT/'tables'/f'{name}.csv',index=False)
    display(df.round(4))
def figure(name):
    plt.tight_layout()
    plt.savefig(OUT/'figures'/f'{name}.pdf',bbox_inches='tight')
    plt.savefig(OUT/'figures'/f'{name}.png',dpi=150,bbox_inches='tight')
    plt.show()
versions={m:__import__(m).__version__ for m in ['numpy','pandas','scipy','sklearn','matplotlib','seaborn','mlxtend','openpyxl','networkx']}
print('Nguồn',COMMIT,'mode',MODE,'data',DATA_MODE)
print(json.dumps(versions,indent=2))
