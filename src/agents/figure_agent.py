import os, csv
try:
    import matplotlib.pyplot as plt
except Exception:
    plt=None

class FigureAgent:
    def __init__(self,cfg):
        self.cfg=cfg

    def generate_figures(self,project_dir,experiments):
        figs=[]
        csvp=experiments.get('csv')
        if csvp and plt:
            xs=[]; ys=[]
            with open(csvp,'r') as fh:
                r=csv.reader(fh)
                next(r)
                for row in r:
                    xs.append(int(row[0])); ys.append(float(row[1]))
            fig_dir=os.path.join(project_dir,'figures')
            os.makedirs(fig_dir,exist_ok=True)
            fp=os.path.join(fig_dir,'accuracy.png')
            plt.figure()
            plt.plot(xs,ys)
            plt.xlabel('epoch')
            plt.ylabel('accuracy')
            plt.title('Demo accuracy curve')
            plt.savefig(fp)
            plt.close()
            figs.append(fp)
        else:
            # fallback: create a simple ascii figure file
            fig_dir=os.path.join(project_dir,'figures')
            os.makedirs(fig_dir,exist_ok=True)
            fp=os.path.join(fig_dir,'accuracy.txt')
            with open(fp,'w') as fh:
                fh.write('ASCII plot fallback — matplotlib not available or CSV missing.')
            figs.append(fp)
        return figs