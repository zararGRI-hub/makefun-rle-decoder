import sys,re
s=sys.stdin.buffer.read().strip()
out=[]
for m in re.finditer(rb'([a-z])(\d+)',s):
    out.append(m.group(1)*int(m.group(2)))
sys.stdout.buffer.write(b''.join(out))
