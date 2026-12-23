"""Only read local PoB2 saves. Pass the selected file as data to a short-lived worker."""
from datetime import datetime
from pathlib import Path
import json
import hashlib
import subprocess
import sys
import math
import re
import threading
from functools import lru_cache
from xml.etree import ElementTree as ET
from fastapi import HTTPException

ROOT=Path(__file__).resolve().parent
gate=threading.Lock()
batch_gate=threading.Lock()
plan_gate=threading.Lock()
next_gate=threading.Lock()
LIMIT=4*1024*1024
# compare.lua and plan.lua patch two gaps in this PoB release (melee flags, second-weapon hits).
# A newer engine may fix them upstream, so the results say when the engine differs.
ENGINE='0.26.0'

@lru_cache(maxsize=1)
def engine():
    try:
        return ET.parse(ROOT/'.advisor/pob/manifest.xml').getroot().find('Version').get('number','?')
    except (OSError,ET.ParseError,AttributeError):
        return '?'

def stamped(report):
    version=engine()
    note='' if version==ENGINE else f'Path of Building {version} is not the {ENGINE} release these corrections were written for. Check the numbers in PoB.'
    return dict(report,engine=version,engineWarning=note)

def saves(docs):
    folders=[ROOT/'.advisor/planner/Builds',ROOT/'Builds']
    folders.extend(d/'Path of Building (PoE2)'/'Builds' for d in docs)
    seen=set()
    for folder in folders:
        if not folder.is_dir():
            continue
        for path in folder.rglob('*.xml'):
            try:
                real=path.resolve()
                if not real.is_relative_to(folder.resolve()) or real in seen:
                    continue
                seen.add(real)
                st=real.stat()
                if 0<st.st_size<=LIMIT:
                    uid=hashlib.sha256(f'{real}:{st.st_mtime_ns}:{st.st_size}'.encode()).hexdigest()
                    yield uid,real,dict(id=uid,name=real.stem,stamp=st.st_mtime,
                        saved=datetime.fromtimestamp(st.st_mtime).isoformat(timespec='seconds'))
            except OSError:
                continue

# Highest area level in acts 1-4, then the interludes. The campaign adds -10% resistance per step.
ACTS=(15,32,45,53,57,61)

def act_for(level):
    return next((i for i,top in enumerate(ACTS,1) if level<=top),7)

def checked(raw):
    try:
        if b'<!DOCTYPE' in raw.upper():
            raise ValueError
        root=ET.fromstring(raw)
        if root.tag!='PathOfBuilding2':
            raise ValueError
        return root
    except (ValueError,ET.ParseError):
        raise HTTPException(422,'Choose a saved Path of Building 2 XML file.')

def configure(raw,scene,enemy,penalty=None):
    """Set the enemy and campaign penalty on an in-memory copy. PoB defaults to an endgame boss. penalty beats the act's own."""
    root=checked(raw)
    if enemy=='pob':
        return raw
    if scene:
        level,act=scene['level'],scene['act']
    else:
        node=root.find('Build')
        try:
            level=max(1,int(node.get('level')))
        except (AttributeError,TypeError,ValueError):
            raise HTTPException(422,'This save has no character level.')
        act=act_for(level)
    config=root.find('Config')
    if config is None:
        config=ET.SubElement(root,'Config',activeConfigSet='1')
    active=config.get('activeConfigSet','1')
    chosen=next((s for s in config.findall('ConfigSet') if s.get('id')==active),None)
    if chosen is None:
        chosen=ET.SubElement(config,'ConfigSet',id=active)
    for item in chosen.findall('Input'):
        if re.match('enemy|presetBoss|resistancePenalty',item.get('name','')):
            chosen.remove(item)
    ET.SubElement(chosen,'Input',name='enemyIsBoss',string='Boss' if enemy=='boss' else 'None')
    ET.SubElement(chosen,'Input',name='enemyLevel',number=str(level))
    ET.SubElement(chosen,'Input',name='resistancePenalty',number=str(-10*(act-1) if penalty is None else penalty))
    return ET.tostring(root,encoding='utf-8')

@lru_cache(maxsize=24)
def calculate(raw,group,slot):
    if raw:
        checked(raw)
    slow=group in (-1,-3)
    with {-1:batch_gate,-3:plan_gate}.get(group,gate):
        try:
            p=subprocess.run([str(Path(sys.executable).with_name('python.exe')),'-B',
                              str(ROOT/'pob_worker.py'),str(group),str(slot)],
                              cwd=ROOT,input=raw,capture_output=True,timeout=240 if slow else 65,
                              # The build plan takes most of a minute. It must never compete with the game.
                              creationflags=subprocess.CREATE_NO_WINDOW|(subprocess.BELOW_NORMAL_PRIORITY_CLASS if group==-3 else 0))
            if p.returncode:
                if b'No active gem group' in p.stderr:
                    raise HTTPException(422,'No enabled active gems found. Import Items and Skills, then save again.')
                raise HTTPException(422,'PoB could not calculate this skill. Check the selected skill, weapon set and export in PoB.')
            report=json.loads(p.stdout.split(b'ADVISOR_RESULT=')[-1].splitlines()[0])
            return allocate(report) if group==-1 else report
        except (OSError,subprocess.TimeoutExpired,ValueError,IndexError):
            raise HTTPException(503,'Calculation unavailable. Verify the local PoB engine and try again.')

def allocate(report):
    # Maximize the sum of relative gains without overspending shared support attributes.
    limits=tuple(int(v//5) for v in report['stats'])
    states={(0,0,0):(0,[])}
    for row in report['groups']:
        choices=[dict(names=[s['name'] for s in row['slots']],colors=row.get('original',[]),total=row.get('base',0),keep=True)]
        best=row.pop('best',{})
        if row.get('base',0)>0 and best and not row.get('error'):
            choices.extend(v for v in best.values() if v['total']>row['base']*1.001)
            row['peak']=max((v for v in choices if all(v['colors'].count(i+1)<=limits[i] for i in range(3))),key=lambda v:v['total'],default=None)
        next_states={}
        for used,(score,plan) in states.items():
            for v in choices:
                cost=tuple(used[i]+v['colors'].count(i+1) for i in range(3))
                if any(a>b for a,b in zip(cost,limits)):continue
                gain=score+(math.log(v['total']/row['base']) if not v.get('keep') else 0)
                if cost not in next_states or next_states[cost][0]<gain:
                    next_states[cost]=(gain,plan+[v])
        states=next_states
    if states:
        used,(_,plan)=max(states.items(),key=lambda p:p[1][0])
        report['used']=used
        for row,v in zip(report['groups'],plan):row['pick']=v
    return report

def compare(docs,uid,group,slot,enemy='boss',scene_for=lambda name:None):
    if uid=='sample':
        return stamped(calculate(b'',group,slot))
    for token,path,_ in saves(docs):
        if token==uid:
            try:
                raw=path.read_bytes()
            except OSError:
                break
            if raw and len(raw)<=LIMIT:
                scene=scene_for(path.stem)
                return stamped(dict(calculate(configure(raw,scene,enemy),group,slot),scene=scene))
    raise HTTPException(409,'Snapshot changed. Refresh to use the latest save.')

def latest(docs,player):
    found=[(meta,uid) for uid,_,meta in saves(docs) if meta['name'].lower()==player.lower()]
    if not found:
        raise HTTPException(404,'No saved build for this character.')
    meta,uid=max(found,key=lambda f:f[0]['stamp'])
    return meta,uid

def survival(docs,player,enemy,scene_for):
    meta,uid=latest(docs,player)
    return dict(compare(docs,uid,-2,0,enemy,scene_for),saved=meta['saved'])

def plan(docs,player,tier,enemy,scene_for,guide):
    """Rotation, passives, supports and new skills on one score. guide is a set of passive ids."""
    meta,uid=latest(docs,player)
    return dict(mark(compare(docs,uid,-3,tier,enemy,scene_for),guide),saved=meta['saved'])

def upcoming(docs,player):
    """The best next support for each skill. unlock.py keeps its own answer, so only a new save costs time."""
    meta,uid=latest(docs,player)
    path=next((p for token,p,_ in saves(docs) if token==uid),None)
    try:
        raw=path.read_bytes()
        checked(raw)
        with next_gate:
            p=subprocess.run([str(Path(sys.executable).with_name('python.exe')),'-B',str(ROOT/'unlock.py'),'--stdin','--json'],
                             cwd=ROOT,input=raw,capture_output=True,timeout=180,
                             creationflags=subprocess.CREATE_NO_WINDOW|subprocess.BELOW_NORMAL_PRIORITY_CLASS)
        return dict(json.loads(p.stdout),saved=meta['saved'])
    except (AttributeError,OSError,subprocess.TimeoutExpired,ValueError):
        raise HTTPException(503,'Could not rank your supports. Run python unlock.py to see why.')

def mark(report,guide):
    """Flag passives the player's guide also takes, and rank the guide's own nearby ones. Leaves the cached report alone."""
    def flag(node):
        return dict(node,guide=node['id'] in guide)
    passives={}
    for goal,side in report['passives'].items():
        rows=[dict(r,target=flag(r['target']),path=[flag(n) for n in r['path']]) for r in side['rows']]
        passives[goal]=dict(rows=rows,next=dict(side['next'],nodes=[flag(n) for n in side['next']['nodes']]))
    near=[r for r in report['reach'] if r['id'] in guide and r['damage']+r['safe']>.002]
    near.sort(key=lambda r:(-(r['damage']+r['safe'])/r['cost'],r['id']))
    slim={k:v for k,v in report.items() if k!='reach'}
    return dict(slim,passives=passives,weak=[flag(n) for n in report['weak']],guide=near[:4],guided=bool(guide))
