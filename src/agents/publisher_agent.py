import os, json
def _write(path,content):
    with open(path,'w',encoding='utf-8') as fh: fh.write(content)

class PublisherAgent:
    def __init__(self,cfg):
        self.cfg=cfg

    def package(self,project_dir,topic,paper_md,bib,figs,slides_md,extracted,experiments):
        out=project_dir
        os.makedirs(out,exist_ok=True)
        paper_md_path=os.path.join(out,'paper.md')
        _write(paper_md_path,paper_md)
        bib_path=os.path.join(out,'references.bib')
        _write(bib_path,bib)
        slides_path=os.path.join(out,'slides.md')
        _write(slides_path,slides_md)
        # copy any figs if paths provided
        manifest={'topic':topic,'paper_md':paper_md_path,'bib':bib_path,'slides':slides_path,'figures':figs,'provenance':[]}
        # provenance: list simple metadata
        for p in extracted:
            manifest['provenance'].append({'id':p['meta']['id'],'title':p['meta']['title']})
        manifest_path=os.path.join(out,'manifest.json')
        with open(manifest_path,'w',encoding='utf-8') as fh:
            json.dump(manifest,fh,indent=2)
        return out