import os, datetime
class PaperWriterAgent:
    def __init__(self,cfg):
        self.cfg=cfg

    def generate_paper(self,outline,extracted_papers,experiments):
        parts=[]
        parts.append(f"# {outline['title']}\n")
        parts.append('## Abstract\n')
        parts.append('This automated survey synthesizes recent work and reproduces a small experiment.\n\n')
        parts.append('## Introduction\n')
        parts.append('This paper was produced by Agent Research Scientist which automates literature search and synthesis.\n\n')
        for sec in outline['sections']:
            parts.append(f"## {sec['heading']}\n")
            parts.append(f"Writeup for {sec['heading']} goes here.\n\n")
        parts.append('## References\n')
        # simple refs
        for p in extracted_papers:
            m=p['meta']
            parts.append(f"- {m['title']} — {', '.join(m['authors'])} ({m['year']})\n")
        md='\n'.join(parts)
        # add timestamp footer
        md += f"\nGenerated on {datetime.datetime.utcnow().isoformat()} UTC\n"
        return md