from pathlib import Path
root=Path(__file__).resolve().parent
def compose():
    names=['exam_mid.md','exam_final_a.md','exam_final_b.md','book_glossary.md']
    text='\n\n'.join((root/name).read_text(encoding='utf-8') for name in names)
    for a,b in [('có75%','có 75%'),('nền80%','nền 80%'),('trong4','trong 4'),('trong3','trong 3')]:text=text.replace(a,b)
    (root/'book_exams.md').write_text(text,encoding='utf-8')
if __name__=='__main__':compose()
