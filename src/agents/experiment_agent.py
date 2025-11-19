import os, csv, random
class ExperimentAgent:
    def __init__(self,cfg):
        self.cfg=cfg

    def run_small_experiments(self,project_dir,extracted_papers):
        # For demo, produce a synthetic CSV of results
        exp_dir=os.path.join(project_dir,'experiments')
        os.makedirs(exp_dir,exist_ok=True)
        csv_path=os.path.join(exp_dir,'results.csv')
        rows=[['epoch','accuracy']]
        acc=0.4
        for e in range(1,11):
            acc += random.random()*0.05
            rows.append([e,round(min(acc,0.99),4)])
        with open(csv_path,'w',newline='') as fh:
            writer=csv.writer(fh)
            writer.writerows(rows)
        return {'csv':csv_path}