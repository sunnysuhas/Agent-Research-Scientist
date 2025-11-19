import re
class EditorAgent:
    def __init__(self,cfg):
        self.cfg=cfg

    def refine(self, draft_md):
        # trivial edits: remove duplicate blank lines and fix spacing
        text=re.sub(r"\n{3,}","\n\n", draft_md)
        text=text.replace('  ',' ')
        return text