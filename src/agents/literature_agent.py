import os, glob, json
class LiteratureAgent:
    """Simple literature agent that reads example text 'papers' from examples/papers/*.txt"""
    def __init__(self,cfg):
        self.cfg=cfg
        self.examples_dir='examples/papers'

    def search_and_fetch(self, query, max_results=10):
        # For the demo we simply list files in examples/papers
        files=glob.glob(os.path.join(self.examples_dir,'*.txt'))
        papers=[]
        for i,f in enumerate(files[:max_results]):
            with open(f,'r',encoding='utf-8') as fh:
                text=fh.read()
            meta={'id':os.path.basename(f).replace('.txt',''),
                  'title':self._extract_title(text),
                  'authors':['A. Researcher'],
                  'year':2024,
                  'abstract':self._extract_abstract(text),
                  'path':f}
            papers.append({'meta':meta,'raw':text})
        return papers

    def _extract_title(self,text):
        lines=[l.strip() for l in text.splitlines() if l.strip()]
        return lines[0] if lines else 'Untitled'

    def _extract_abstract(self,text):
        # crude: take first paragraph after title
        lines=text.splitlines()
        if len(lines)>1:
            return lines[1].strip()
        return ''