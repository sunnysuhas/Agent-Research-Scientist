class ExtractorAgent:
    def __init__(self,cfg):
        self.cfg=cfg

    def extract_all(self,papers):
        extracted=[]
        for p in papers:
            text=p['raw']
            sections=self._split_sections(text)
            extracted.append({'meta':p['meta'],'sections':sections,'raw':text})
        return extracted

    def _split_sections(self,text):
        # crude heuristics: split by lines starting with '##' or blank lines into paragraphs
        paras=[p.strip() for p in text.split('\n\n') if p.strip()]
        # map first para to abstract, rest as bodies
        data={'abstract':paras[0] if paras else '',
              'body':'\n\n'.join(paras[1:]) if len(paras)>1 else ''}
        return data