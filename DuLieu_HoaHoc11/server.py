#!/usr/bin/env python3
"""Optional LAN server for the 5-game chemistry WebApp.
Python 3 standard library only; SQLite stored on this computer.
Do not expose to public internet without HTTPS and proper admin authentication.
"""
from __future__ import annotations
import argparse
from datetime import datetime,timezone
import hashlib
from http.server import BaseHTTPRequestHandler,ThreadingHTTPServer
import hmac
import json
import os
from pathlib import Path
import re
import math
import sqlite3
import threading
from urllib.parse import urlsplit

ROOT=Path(__file__).resolve().parent
WEB_ROOT=ROOT.parent  # index.html is placed outside the support folder
DB=ROOT/'du_lieu_hoc_sinh.sqlite3'
LOCK=threading.RLock()
BANK=json.loads((ROOT/'ngan_hang_128_cau_khong_trung.json').read_text(encoding='utf-8'))['questions']
TF=json.loads((ROOT/'ngan_hang_36_dung_sai.json').read_text(encoding='utf-8'))['questions']
KEYS={q['id']:q for q in BANK}
TFS={q['id']:q for q in TF}
EXAMS={e['id']:e for e in json.loads((ROOT/'de_on_tap_3_lan.json').read_text(encoding='utf-8'))}
TEACHER_TOKEN=os.environ.get('TEACHER_TOKEN','').strip()


def now(): return datetime.now(timezone.utc).isoformat(timespec='seconds')
def dbconnect():
    conn=sqlite3.connect(DB,timeout=15)
    conn.execute('PRAGMA journal_mode=WAL')
    return conn

def initdb():
    with LOCK,dbconnect() as db:
        db.executescript('''
        CREATE TABLE IF NOT EXISTS visits(visitor_id TEXT PRIMARY KEY, created_at TEXT NOT NULL, last_seen TEXT NOT NULL, view_count INTEGER NOT NULL DEFAULT 1);
        CREATE TABLE IF NOT EXISTS submissions(
            id TEXT PRIMARY KEY,visitor_id TEXT NOT NULL,student_key TEXT NOT NULL,
            name TEXT NOT NULL,class_name TEXT NOT NULL,mode TEXT NOT NULL,
            game TEXT NOT NULL, correct INTEGER NOT NULL,total INTEGER NOT NULL,
            score INTEGER NOT NULL,pct INTEGER NOT NULL, verified INTEGER NOT NULL,
            created_at TEXT NOT NULL, answers_json TEXT NOT NULL);
        CREATE INDEX IF NOT EXISTS idx_submissions_student ON submissions(student_key);
        CREATE INDEX IF NOT EXISTS idx_submissions_created ON submissions(created_at);
        ''')

def valid_id(v,limit=100):
    return isinstance(v,str) and len(v)<=limit and bool(re.fullmatch(r'[A-Za-z0-9_.:-]{8,100}',v))
def clean_text(v,maxlen):
    if not isinstance(v,str): return ''
    v=' '.join(v.strip().split())
    return v[:maxlen]

def summarize():
    with LOCK,dbconnect() as db:
        u,page=db.execute('SELECT count(*),coalesce(sum(view_count),0) FROM visits').fetchone()
        stu=db.execute('SELECT count(distinct student_key) FROM submissions').fetchone()[0]
        allruns=db.execute('SELECT count(*) FROM submissions').fetchone()[0]
        verified=db.execute('SELECT count(*) FROM submissions WHERE verified=1').fetchone()[0]
        exam_students=db.execute("SELECT count(distinct student_key) FROM submissions WHERE mode IN ('exam','source_exam')").fetchone()[0]
        exam_submissions=db.execute("SELECT count(*) FROM submissions WHERE mode IN ('exam','source_exam')").fetchone()[0]
    return {'unique_visitors':u,'page_views':page,'students':stu,'submissions':allruns,'verified_submissions':verified,'exam_students':exam_students,'exam_submissions':exam_submissions,'visitor_definition':'Một mã trình duyệt; không tương đương một người thực'}


def source_numeric_match(value,target):
    if value is None or not isinstance(value,(str,int,float)):return False
    raw=str(value).strip().replace(',','.').replace('−','-').replace('–','-')
    if not re.fullmatch(r'[+-]?(?:\d+(?:\.\d*)?|\.\d+)(?:e[+-]?\d+)?',raw,re.I):return False
    actual=float(raw); expected=float(str(target).replace(',','.'))
    if not math.isfinite(actual):return False
    original=str(target).replace(',','.')
    decimals=len(original.split('.')[1]) if '.' in original else 0
    tolerance=0.5000001*10**(-decimals) if decimals else 1e-8
    return abs(actual-expected)<=tolerance+1e-10*max(1,abs(expected))

def grade_source_exam(exam_id,pairs):
    if exam_id not in EXAMS:raise ValueError('Mã đề ôn tập không hợp lệ')
    ex=EXAMS[exam_id]
    if not isinstance(pairs,list):raise ValueError('Danh sách câu trả lời không hợp lệ')
    items={}
    for q in ex['single']:items[q['id']]=('mc',q)
    for q in ex['tf']:
        for statement in q['statements']:items[q['id']+'-'+statement['letter']]=('tf',statement)
    for q in ex['short']:items[q['id']]=('sa',q)
    if len(pairs)!=len(items):raise ValueError('Bài nộp thiếu hoặc thừa mã câu hỏi')
    answers={}
    for pair in pairs:
        if not isinstance(pair,dict) or pair.get('id') not in items:raise ValueError('Mã câu hỏi trong đề không hợp lệ')
        kid=pair['id']
        if kid in answers:raise ValueError('Mã câu hỏi bị trùng')
        v=pair.get('selected',None)
        typ,_=items[kid]
        if typ=='mc' and v is not None and (type(v) is not int or v not in (0,1,2,3)):raise ValueError('Đáp án A-D không hợp lệ')
        if typ=='tf' and v is not None and type(v) is not bool:raise ValueError('Đáp án đúng/sai không hợp lệ')
        if typ=='sa' and v is not None and (not isinstance(v,str) or len(v)>40):raise ValueError('Đáp số không hợp lệ')
        answers[kid]=v
    mc_pts=tf_pts=sa_pts=0.0
    correct=0
    for q in ex['single']:
        ans=answers[q['id']];ok=ans is not None and ans==q['answer']
        if q.get('needs_teacher_review'):
            mc_pts+=0.25
        elif q['id']!='L2-MC-15':
            mc_pts+=0.25*ok;correct+=int(ok)
    for q in ex['tf']:
        count=0
        for st in q['statements']:
            v=answers[q['id']+'-'+st['letter']]
            ok=v is not None and v==st['answer']
            count+=int(ok);correct+=int(ok)
        tf_pts+=[0,0.1,0.25,0.5,1][count]
    for q in ex['short']:
        ok=source_numeric_match(answers[q['id']],q['answer'])
        sa_pts+=0.25*ok;correct+=int(ok)
    points=round(mc_pts+tf_pts+sa_pts+1e-9,2)
    total=18+4*len(ex['tf'])+len(ex['short'])-sum(bool(q.get('needs_teacher_review')) for q in ex['single'])
    score=round(points*10)
    return correct,total,score,round(points*10), [{'id':k,'selected':v} for k,v in answers.items()]

class Handler(BaseHTTPRequestHandler):
    server_version='Chem11Education/2.0'
    def log_message(self,fmt,*args):
        print('%s %s' %(self.log_date_time_string(),fmt%args))
    def send(self,obj,status=200):
        body=json.dumps(obj,ensure_ascii=False,separators=(',',':')).encode('utf-8')
        self.send_response(status)
        self.send_header('Content-Type','application/json; charset=utf-8')
        self.send_header('Content-Length',str(len(body)))
        self.send_header('Cache-Control','no-store')
        self.send_header('X-Content-Type-Options','nosniff')
        self.send_header('Referrer-Policy','no-referrer')
        self.end_headers();self.wfile.write(body)
    def do_GET(self):
        url=urlsplit(self.path).path
        if url in ('/','/index.html'):
            b=(WEB_ROOT/'index.html').read_bytes();self.send_response(200)
            self.send_header('Content-Type','text/html; charset=utf-8')
            self.send_header('Content-Length',str(len(b)))
            self.send_header('Cache-Control','no-store')
            self.send_header('X-Content-Type-Options','nosniff')
            self.end_headers();self.wfile.write(b);return
        if url=='/api/status':return self.send({'online':True,'central_storage':True,'teacher_dashboard_enabled':bool(TEACHER_TOKEN)})
        if url=='/api/public-stats':return self.send(summarize())
        if url=='/api/teacher/submissions':
            if not self.is_teacher():return self.send({'error':'Không được phép xem dữ liệu học sinh'},401)
            with LOCK,dbconnect() as db:
                rows=db.execute('SELECT id,created_at,name,class_name,mode,game,correct,total,score,pct,verified FROM submissions ORDER BY created_at DESC LIMIT 1000').fetchall()
            return self.send({'summary':summarize(),'submissions':[dict(zip(['id','created_at','name','class_name','mode','game','correct','total','score','pct','verified'],r)) for r in rows]})
        self.send({'error':'Không tìm thấy đường dẫn'},404)
    def is_teacher(self):
        head=self.headers.get('X-Teacher-Token','')
        return bool(TEACHER_TOKEN) and hmac.compare_digest(head,TEACHER_TOKEN)
    def json_body(self):
        try:n=int(self.headers.get('Content-Length','0'))
        except ValueError:raise ValueError('Dữ liệu không hợp lệ')
        if n<2 or n>40000:raise ValueError('Dữ liệu quá lớn hoặc rỗng')
        try:data=json.loads(self.rfile.read(n).decode('utf-8'))
        except (UnicodeError,json.JSONDecodeError):raise ValueError('JSON không hợp lệ')
        if not isinstance(data,dict):raise ValueError('Yêu cầu phải là đối tượng JSON')
        return data
    def do_POST(self):
        path=urlsplit(self.path).path
        if path not in ('/api/visit','/api/submission'):return self.send({'error':'Không tìm thấy API'},404)
        try:
            data=self.json_body()
            if path=='/api/visit':
                visitor=data.get('visitor_id')
                if not valid_id(visitor):raise ValueError('Mã truy cập không hợp lệ')
                stamp=now()
                with LOCK,dbconnect() as db:
                    db.execute('''INSERT INTO visits(visitor_id,created_at,last_seen,view_count) VALUES(?,?,?,1)
                        ON CONFLICT(visitor_id) DO UPDATE SET last_seen=excluded.last_seen,view_count=visits.view_count+1''',(visitor,stamp,stamp))
                return self.send({'ok':True,'stats':summarize()})
            visitor=data.get('visitor_id');sid=data.get('submission_id')
            if not valid_id(visitor) or not valid_id(sid):raise ValueError('Thiếu mã học sinh/bài nộp')
            if data.get('consent') is not True:raise ValueError('Chưa xác nhận cho phép lưu tập trung')
            name=clean_text(data.get('name'),90);klass=clean_text(data.get('class_name'),40)
            if len(name)<2 or len(klass)<2:raise ValueError('Cần nhập họ tên và lớp')
            mode=clean_text(data.get('mode'),40);game=clean_text(data.get('game'),55)
            if mode not in ('practice','true_false','game','exam','game_practice','source_exam'):raise ValueError('Hình thức bài nộp không hợp lệ')
            pairs=data.get('answers',[])
            if not isinstance(pairs,list) or len(pairs)>60:raise ValueError('Danh sách câu trả lời không hợp lệ')
            correct=total=score=pct=0;verified=0;details=[]
            if mode=='source_exam':
                correct,total,score,pct,details=grade_source_exam(game,pairs)
                verified=1
            elif mode in ('practice','true_false'):
                ref=TFS if mode=='true_false' else KEYS
                if not pairs:raise ValueError('Bài làm chưa có câu trả lời')
                if len(pairs)!=len({x.get('id') for x in pairs if isinstance(x,dict)}):raise ValueError('Câu trả lời trùng mã')
                for pair in pairs:
                    if not isinstance(pair,dict) or pair.get('id') not in ref:raise ValueError('Mã câu hỏi không hợp lệ')
                    q=ref[pair['id']];choice=pair.get('selected',None)
                    if mode=='true_false':
                        if choice is not None and type(choice) is not bool:raise ValueError('Đáp án đúng/sai không hợp lệ')
                    else:
                        if choice is not None and (type(choice) is not int or not 0<=choice<=3):raise ValueError('Đáp án A-D không hợp lệ')
                    ok=choice==q['answer'] if choice is not None else False
                    correct+=int(ok);details.append({'id':q['id'],'selected':choice,'correct':ok})
                total=len(pairs);score=correct*10;pct=round(correct*100/total);verified=1
            else:
                # The original five games may have teacher-edited banks: record their own result, not an independently verified score.
                total=data.get('total');correct=data.get('correct');score=data.get('score')
                if any(type(x) is not int for x in (total,correct,score)) or not 1<=total<=60 or not 0<=correct<=total or not 0<=score<=total*100:
                    raise ValueError('Điểm/lượt làm bài không hợp lệ')
                pct=round(100*correct/total)
                details=pairs
            skey=hashlib.sha256((name.casefold()+'|'+klass.casefold()).encode('utf-8')).hexdigest()
            with LOCK,dbconnect() as db:
                db.execute('''INSERT OR IGNORE INTO submissions VALUES(?,?,?,?,?,?,?,?,?,?,?,?,?,?)''',(sid,visitor,skey,name,klass,mode,game,correct,total,score,pct,verified,now(),json.dumps(details,ensure_ascii=False)))
            return self.send({'ok':True,'verified':bool(verified),'stats':summarize()})
        except (ValueError,TypeError) as e:return self.send({'error':str(e)},400)
        except sqlite3.Error as e:
            print('Database error:',str(e));return self.send({'error':'Lỗi cơ sở dữ liệu'},500)

if __name__=='__main__':
    ap=argparse.ArgumentParser(description='Máy chủ WebApp 5 trò chơi – lưu SQLite')
    ap.add_argument('--host',default='127.0.0.1',help='Mặc định chỉ máy này; dùng 0.0.0.0 để cho phép truy cập LAN')
    ap.add_argument('--port',type=int,default=8765)
    args=ap.parse_args()
    if TEACHER_TOKEN and len(TEACHER_TOKEN)<12:
        raise SystemExit('TEACHER_TOKEN phải có ít nhất 12 ký tự')
    initdb()
    print('WebApp:',f'http://{args.host}:{args.port}/')
    print('SQLite:',DB)
    print('Teacher access:', 'enabled' if TEACHER_TOKEN else 'disabled (set TEACHER_TOKEN in environment)')
    ThreadingHTTPServer((args.host,args.port),Handler).serve_forever()
