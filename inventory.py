import re,csv,hashlib,json
from pathlib import Path
root=Path('platform')
def table(name,*cols):
    w=csv.writer(open('review/'+name+'.csv','w',newline=''))
    w.writerow(cols)
    return w
inv=table('inventory','path','bytes','area','imports','exports','route or test','changed')
actions=table('actions','action','line','guard references and restrictions','submitted field literals')
for entry in Path('review/SHA256SUMS').read_text().splitlines():
    digest,name=entry.split('  ',1)
    p=root/name
    data=p.read_bytes()
    assert hashlib.sha256(data).hexdigest()==digest,name
    s=data.decode(errors='ignore') if p.suffix in ['.ts','.tsx','.mjs'] else ''
    route='/'+str(p.parent.relative_to(root/'app')).replace('.','') if p.name in ['page.tsx','route.ts'] else name if name.startswith('tests/') else ''
    inv.writerow([name,len(data),name.split('/')[0],', '.join(re.findall(r'from "([^"]+)"',s)),', '.join(re.findall(r'export (?:default )?(?:async )?(?:function|const|interface|type|class) (\w+)',s)),route,'no'])
    if name=='lib/actions.ts':
        for m in re.finditer(r'^export async function (\w+).*?^}',s,re.M|re.S):
            block=m.group()
            guards=[x.strip() for x in block.splitlines() if re.search('writer\\(|registerWrite|requireAdmin|requireTeamManager|rolesOn|currentActor|currentPerson|role |admin|member|partner|client_lead',x)]
            actions.writerow([m[1],s[:m.start()].count('\n')+1,' / '.join(guards) or 'inspect session or delegated checks',', '.join(sorted(set(re.findall(r'(?:fd, |fd.get\()"([^"]+)"',block))))])
deps=table('dependencies','path','version')
for k,v in json.loads((root/'package-lock.json').read_text())['packages'].items(): deps.writerow([k,v.get('version')])
