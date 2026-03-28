#!/usr/bin/env python3
"""FSM — define states and transitions, process input sequences."""
import sys, json
class FSM:
    def __init__(self, states, transitions, start, accept):
        self.states=states; self.trans=transitions; self.start=start; self.accept=set(accept); self.current=start
    def reset(self): self.current=self.start
    def step(self, symbol):
        key=(self.current,symbol)
        if key in self.trans: self.current=self.trans[key]; return True
        return False
    def run(self, input_seq, trace=False):
        self.reset()
        for s in input_seq:
            old=self.current
            if not self.step(s):
                if trace: print(f"  {old} --{s}--> STUCK"); return False
            if trace: print(f"  {old} --{s}--> {self.current}")
        return self.current in self.accept
EXAMPLES={
    "even_zeros": FSM({"S0","S1"},{("S0","0"):"S1",("S0","1"):"S0",("S1","0"):"S0",("S1","1"):"S1"},"S0",["S0"]),
    "ends_ab": FSM({"q0","q1","q2"},{("q0","a"):"q1",("q0","b"):"q0",("q1","a"):"q1",("q1","b"):"q2",("q2","a"):"q1",("q2","b"):"q0"},"q0",["q2"]),
}
def cli():
    name=sys.argv[1] if len(sys.argv)>1 else "even_zeros"
    inp=sys.argv[2] if len(sys.argv)>2 else "01001"
    fsm=EXAMPLES.get(name)
    if not fsm: print(f"Unknown: {name}. Available: {list(EXAMPLES.keys())}"); sys.exit(1)
    result=fsm.run(inp, trace="-v" in sys.argv)
    print(f"  Input '{inp}': {'ACCEPT' if result else 'REJECT'}")
if __name__=="__main__": cli()
