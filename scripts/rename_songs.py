import os,re
p='songs'
files=sorted(os.listdir(p))
print('Before:')
for f in files:
    print('  ',f)
# mapping by keywords
mapping={
    'adhento':'adhento-gaani.mp3',
    'jersey':'adhento-gaani.mp3',
    'samjho':'samjho-na.mp3',
    'aditya':'samjho-na.mp3',
    'hi nanna':'hi-nanna.mp3',
    'ammaadi':'hi-nanna.mp3',
    'hesham':'hi-nanna.mp3',
    'nuvvena':'nuvvena.mp3',
    'anand':'nuvvena.mp3'
}
used=set()
for fname in files:
    low=fname.lower()
    src=os.path.join(p,fname)
    target=None
    for k,v in mapping.items():
        if k in low:
            target=os.path.join(p,v)
            break
    if not target:
        # any remaining mp3 -> treat as nuvvena if not matched
        if fname.lower().endswith('.mp3'):
            target=os.path.join(p,'nuvvena.mp3')
    if target:
        if os.path.abspath(src)!=os.path.abspath(target):
            if os.path.exists(target):
                # avoid overwrite: append number
                i                   base=os.path.splitext(target)[0]
                while True:
                    cand=f"{base}-{i}.mp3"
                    if not os.path.exists(cand):
                        target=cand
                        break
                    i+=1
            os.rename(src,target)
            used.add(os.path.basename(target))
print('\nAfter:')
for f in sorted(os.listdir(p)):
    print('  ',f)
