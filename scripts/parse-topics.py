#!/usr/bin/env python3
"""Regenerate data/topics.json from content/T_TOPICS.md (Python standard library only)."""
from pathlib import Path
import json,re
ROOT=Path(__file__).resolve().parents[1]
SOURCE=ROOT/"content/T_TOPICS.md"; OUTPUT=ROOT/"data/topics.json"
MAP={"JAVA":("JAVA","Java","coffee"),"ORACLE DATABASE":("ORACLE","Oracle Database","database"),"SPRING FRAMEWORK":("SPRING","Spring Framework","layers"),"SYSTEM DESIGN":("SYSTEM-DESIGN","System Design","workflow"),"MICROSERVICES — OPTIMIZED TOPICS":("MICROSERVICES","Microservices","boxes"),"GIT":("GIT","Git","git-branch")}
cats=[]; cat=None; topic=None
for raw in SOURCE.read_text(encoding="utf-8-sig").splitlines():
 line=raw.strip().replace("\ufeff","").replace("\u200c","").replace("\u200b","").strip()
 if not line: continue
 h=re.match(r"^#{1,2}\s+(.+?)\s*$",line)
 if h and h.group(1) in MAP:
  cid,name,ico=MAP[h.group(1)];cat={"id":cid,"name":name,"icon":ico,"topics":[]};cats.append(cat);topic=None;continue
 m=re.match(r"^#{2,3}\s+([A-Z]\d{2})\.\s+(.+?)\s*$",line)
 if m:
  if cat is None: raise ValueError("Topic found before category: "+line)
  topic={"id":m.group(1),"title":m.group(2),"description":"","source":"T_TOPICS.md","concepts":[]};cat["topics"].append(topic);continue
 if line.startswith("- ") and topic:
  text=line[2:].strip()
  if not(text.startswith("[") and "](" in text):topic["concepts"].append({"id":f"{topic['id']}-C{len(topic['concepts'])+1:02d}","title":text})
nt=sum(len(c["topics"]) for c in cats);nc=sum(len(t["concepts"]) for c in cats for t in c["topics"])
if len(cats)!=6 or nt!=47:raise ValueError(f"Expected 6 categories/47 topics, got {len(cats)}/{nt}")
data={"meta":{"title":"Technical Knowledge Hub","source":"content/T_TOPICS.md","categoryCount":len(cats),"topicCount":nt,"conceptCount":nc},"categories":cats}
OUTPUT.write_text(json.dumps(data,ensure_ascii=False,indent=2),encoding="utf-8");print(f"Generated {OUTPUT} ({nt} topics, {nc} concepts)")
