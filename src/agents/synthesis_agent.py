from collections import Counter
import math, re
class SynthesisAgent:
    def __init__(self,cfg):
        self.cfg=cfg

    def create_outline_and_gaps(self, extracted_papers, topic):
        # Create a tiny keyword-based clustering and produce an outline
        # Collect top keywords
        corpus=' '.join([p['meta']['abstract']+' '+p['sections']['body'] for p in extracted_papers])
        words=[w.lower() for w in re.findall(r"\\w+", corpus) if len(w)>3]
        freq=Counter(words)
        top=[w for w,_ in freq.most_common(8)]
        outline={'title':f"Survey: {topic}", 'sections':[]}
        outline['sections'].append({'heading':'Introduction','word_est':200})
        outline['sections'].append({'heading':'Background','word_est':400})
        for kw in top[:4]:
            outline['sections'].append({'heading':f'Related work: {kw}','word_est':350})
        outline['sections'].append({'heading':'Experiments','word_est':400})
        outline['sections'].append({'heading':'Discussion and Future Work','word_est':300})
        gaps=['Lack of standardized benchmarks','Inconsistent reporting of baselines']
        return outline,gaps