import os
class CitationAgent:
    def __init__(self,cfg):
        self.cfg=cfg

    def build_bibtex(self, extracted_papers):
        bib_lines=[]
        for i,p in enumerate(extracted_papers, start=1):
            m=p['meta']
            key=f"ref{i}"
            bib_lines.append(f"@article{{{key},\n  title={{{m['title']}}},\n  author={{{' and '.join(m['authors'])}}},\n  year={{{m['year']}}}\n}}\n")
        bib='\n'.join(bib_lines)
        return bib