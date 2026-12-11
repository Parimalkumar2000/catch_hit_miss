import tkinter as tk
from collections import deque

class CacheVisualizer:
    def __init__(self, root):
        self.root=root
        self.root.title("Cache Hit-Miss Visualizer")
        self.root.geometry("700x500")

        self.sequence=["A","B","C","A","D","B","E","A","C"]
        self.index=0
        self.cache=deque(maxlen=3)
        self.hits=0
        self.misses=0

        tk.Label(root,text="Cache Hit-Miss Visualizer",font=("Arial",18,"bold")).pack(pady=10)

        self.seq_label=tk.Label(root,text="Keys: "+"  ".join(self.sequence),font=("Arial",12))
        self.seq_label.pack(pady=10)

        self.current=tk.Label(root,text="Current Key: -",font=("Arial",16,"bold"))
        self.current.pack(pady=10)

        frame=tk.Frame(root)
        frame.pack(pady=10)

        self.slots=[]
        for i in range(3):
            lbl=tk.Label(frame,text="Empty",width=12,height=3,relief="ridge")
            lbl.grid(row=0,column=i,padx=5)
            self.slots.append(lbl)

        tk.Button(root,text="Process Next Key",command=self.step).pack(pady=10)

        self.status=tk.Label(root,text="",font=("Arial",12))
        self.status.pack()

        self.counter=tk.Label(root,text="Hits: 0 | Misses: 0",font=("Arial",14))
        self.counter.pack(pady=10)

    def update_cache(self):
        vals=list(self.cache)
        for i in range(3):
            self.slots[i].config(text=vals[i] if i < len(vals) else 'Empty')

    def step(self):
        if self.index>=len(self.sequence):
            self.status.config(text='Sequence Complete')
            return

        key=self.sequence[self.index]
        self.current.config(text=f'Current Key: {key}')

        if key in self.cache:
            self.hits+=1
            self.status.config(text=f'{key} = HIT',fg='green')
        else:
            self.misses+=1
            self.cache.append(key)
            self.status.config(text=f'{key} = MISS',fg='red')

        self.index+=1
        self.update_cache()
        self.counter.config(text=f'Hits: {self.hits} | Misses: {self.misses}')

root=tk.Tk()
CacheVisualizer(root)
root.mainloop()
