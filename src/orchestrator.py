import os, json
from src.agents.literature_agent import LiteratureAgent
from src.agents.extractor_agent import ExtractorAgent
from src.agents.synthesis_agent import SynthesisAgent
from src.agents.paper_writer_agent import PaperWriterAgent
from src.agents.experiment_agent import ExperimentAgent
from src.agents.figure_agent import FigureAgent
from src.agents.citation_agent import CitationAgent
from src.agents.editor_agent import EditorAgent
from src.agents.slide_agent import SlideAgent
from src.agents.publisher_agent import PublisherAgent

class Orchestrator:
    def __init__(self,cfg):
        self.cfg=cfg
        self.lit=LiteratureAgent(cfg)
        self.extractor=ExtractorAgent(cfg)
        self.synth=SynthesisAgent(cfg)
        self.writer=PaperWriterAgent(cfg)
        self.experiment=ExperimentAgent(cfg)
        self.figure=FigureAgent(cfg)
        self.citation=CitationAgent(cfg)
        self.editor=EditorAgent(cfg)
        self.slide=SlideAgent(cfg)
        self.publisher=PublisherAgent(cfg)

    def run(self,user_input):
        topic=user_input.get('topic','Untitled Topic')
        out_root='outputs'
        os.makedirs(out_root,exist_ok=True)
        project_dir=os.path.join(out_root,'project-001')
        os.makedirs(project_dir,exist_ok=True)

        print('1) Retrieving papers...')
        papers=self.lit.search_and_fetch(topic, user_input.get('max_papers',10))
        print(f'  Found {len(papers)} pseudo-papers.')

        print('2) Extracting structured content...')
        extracted=self.extractor.extract_all(papers)

        print('3) Synthesizing and creating outline...')
        outline,gaps=self.synth.create_outline_and_gaps(extracted,topic)

        print('4) Running small experiments (if available)...')
        experiments=self.experiment.run_small_experiments(project_dir,extracted)

        print('5) Generating figures...')
        figs=self.figure.generate_figures(project_dir,experiments)

        print('6) Writing paper draft...')
        draft_md=self.writer.generate_paper(outline,extracted,experiments)

        print('7) Building citations...')
        bib=self.citation.build_bibtex(extracted)

        print('8) Editing draft...')
        edited=self.editor.refine(draft_md)

        print('9) Creating slides...')
        slides_md=self.slide.create_slides(outline,edited)

        print('10) Publishing package...')
        package=self.publisher.package(project_dir,topic,edited,bib,figs,slides_md,extracted,experiments)
        return package

if __name__=='__main__':
    Orchestrator({}).run({'topic':'demo'})