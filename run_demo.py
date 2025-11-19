from src.orchestrator import Orchestrator
import json, os
cfg={}
runner=Orchestrator(cfg)
user_input={'topic':'Graph Neural Networks for Molecules','max_papers':5}
package=runner.run(user_input)
print('Saved package at:', package)
