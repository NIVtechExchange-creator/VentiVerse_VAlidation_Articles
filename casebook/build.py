import re,glob,os,shutil
SRC='/home/ubuntu/vv/caseart';OUT='/home/ubuntu/vv/casebook'
arts=[]
for md in sorted(glob.glob(f'{SRC}/c*/CS[0-9][0-9]_*.md')):
    if not md.endswith('_Case_Study.md'):continue
    name=os.path.basename(md)[:-3];num=int(name[2:4]);d=f'{OUT}/{name}'
    os.makedirs(d,exist_ok=True);txt=open(md).read()
    for f in set(re.findall(r'!\[[^\]]*\]\(([^)]+)\)',txt)):
        shutil.copy(os.path.join(os.path.dirname(md),f),d)
    open(f'{d}/README.md','w').write(txt)
    pdf=md[:-3]+'.pdf'
    if os.path.exists(pdf):shutil.copy(pdf,d)
    title=re.search(r'^# (.+)$',txt,re.M).group(1)
    ch=', '.join(sorted(set(re.findall(r'Chapter \d+ \([^)]+\)',txt))))
    arts.append((num,name,title,ch))
L=['# VentiVerse Case Studies','','Skill-practice case studies built on the VentiVerse simulator. Each article follows one patient through the settings tried, with VentiVerse blind runs, and refers to the companion chapters of *Mathematical Modeling of Mechanical Ventilation and Respiratory Physiology*. All numerical results are VentiVerse simulation output.','','| Case | Article | Main-book chapters |','|---|---|---|']
for num,name,title,ch in sorted(arts):L.append(f'| {num} | [{title.split(". ",1)[-1]}]({name}/README.md) | {ch} |')
open(f'{OUT}/README.md','w').write('\n'.join(L)+'\n');print(len(arts),'articles')
