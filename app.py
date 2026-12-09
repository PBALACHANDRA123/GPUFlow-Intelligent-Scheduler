from dataclasses import dataclass
import random
@dataclass(frozen=True)
class Job:
 id:int
 duration:int
 memory:int

def schedule(jobs,capacity=16,policy='fifo'):
 if capacity<=0 or any(j.memory<=0 or j.memory>capacity or j.duration<=0 for j in jobs):raise ValueError('Invalid resources')
 if policy not in ('fifo','shortest'):raise ValueError('Invalid policy')
 pending=list(jobs); active=[]; t=0; done=[]
 while pending or active:
  if policy=='shortest':pending.sort(key=lambda j:j.duration)
  while pending and sum(j.memory for j,e in active)+pending[0].memory<=capacity:
   j=pending.pop(0); active.append((j,t+j.duration))
  if active:
   t=min(e for j,e in active); done.extend((j.id,e) for j,e in active if e==t); active=[(j,e) for j,e in active if e>t]
 return {'makespan':t,'mean_completion':sum(e for i,e in done)/max(1,len(done)),'completed':len(done)}
def benchmark():
 r=random.Random(42); jobs=[Job(i,r.randint(1,100),r.randint(2,12)) for i in range(200)]; return {'fifo':schedule(jobs),'shortest':schedule(jobs,policy='shortest'),'jobs':len(jobs),'data':'synthetic, all arrivals at zero; simulated time units'}

if __name__=="__main__":
 import json
 print(json.dumps(benchmark(),indent=2))
