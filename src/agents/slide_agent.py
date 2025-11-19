import os
class SlideAgent:
    def __init__(self,cfg):
        self.cfg=cfg

    def create_slides(self, outline, paper_md):
        # create a simple markdown slide deck (one slide per section)
        slides=['# Slides\n']
        slides.append(f"# {outline.get('title','Slides')}\n")
        slides.append('---\n')
        for s in outline.get('sections',[]):
            slides.append(f"## {s['heading']}\n\nBullets and highlights for {s['heading']}.\n\n---\n")
        md='\n'.join(slides)
        return md