import json
from pathlib import Path
root=Path(__file__).resolve().parent.parent
names=['函数与极限','导数与微分','微分中值定理与导数的应用','不定积分','定积分','定积分的应用','微分方程','向量代数与空间解析几何','多元函数微分法及其应用','重积分','曲线积分与曲面积分','无穷级数']
desc=['从变化的趋势出发，建立微积分的第一块基石。','用切线与变化率，理解局部的数学规律。','把导数变成研究函数与解决问题的工具。','逆着求导的方向，寻找所有原函数。','从无限细分到整体累积，连接微分与积分。','让面积、体积、弧长与物理量拥有统一的语言。','用函数与导数的关系，描述动态世界。','建立空间坐标与方向的几何直觉。','从一条曲线走向多维空间中的变化。','在平面与空间里，计算更广泛的累积量。','沿着曲线和曲面，理解流动与环流。','用无穷多项，逼近函数与周期信号。']
icons=['limit','derivative','curve','integral','area','shape','equation','vector','gradient','double','flux','series']
optional={5:[5],7:[9,10],9:[9,10],10:[5],12:[6]}
chapters=[dict(id=i+1,title=n,description=desc[i],icon=icons[i],volume='上册' if i<7 else '下册',lessons=[]) for i,n in enumerate(names)]
lessons=[]


def read_lecture_notes(directory):
    notes = {}
    for path in sorted(directory.glob('ch*.txt')):
        current = None
        blocks = None
        for line_number, line in enumerate(path.read_text(encoding='utf-8').splitlines(), 1):
            if not line.strip():
                continue
            if line.startswith('# '):
                lesson_id = line[2:].strip()
                assert lesson_id not in notes, (path.name, line_number, lesson_id)
                current = {'units': [], 'steps': [], 'solution': []}
                notes[lesson_id] = current
                blocks = None
                continue
            assert current is not None, (path.name, line_number, line)
            if line.startswith('? '):
                current['goal'] = line[2:].strip()
            elif line.startswith('@ '):
                unit = {'title': line[2:].strip(), 'blocks': []}
                current['units'].append(unit)
                blocks = unit['blocks']
            elif line.startswith('! '):
                current['example'] = line[2:].strip()
                blocks = current['steps']
            elif line.startswith('% '):
                current['transfer'] = line[2:].strip()
                blocks = current['solution']
            else:
                assert blocks is not None, (path.name, line_number, line)
                blocks.append({'formula': line[2:].strip()} if line.startswith('= ') else {'text': line.strip()})
    for lesson_id, note in notes.items():
        assert note['units'], lesson_id
        assert all(unit['title'] and unit['blocks'] for unit in note['units']), lesson_id
    return notes


def read_teaching_notes(path):
    notes = {}
    for line_number, line in enumerate(path.read_text(encoding='utf-8').splitlines(), 1):
        if not line.strip():
            continue
        if line.startswith('# '):
            lesson_id = line[2:]
            assert lesson_id not in notes, (path, line_number, lesson_id)
            lesson = {'units': [], 'steps': [], 'solution': []}
            notes[lesson_id] = lesson
        elif line.startswith('? '):
            lesson['goal'] = line[2:]
        elif line.startswith('@ '):
            unit = {'title': line[2:], 'blocks': []}
            lesson['units'].append(unit)
            blocks = unit['blocks']
        elif line.startswith('! '):
            lesson['example'] = line[2:]
            blocks = lesson['steps']
        elif line.startswith('% '):
            lesson['transfer'] = line[2:]
            blocks = lesson['solution']
        else:
            blocks.append({'formula': line[2:]} if line.startswith('= ') else {'text': line})

    for lesson_id, lesson in notes.items():
        assert all(lesson.get(key) for key in ('goal', 'example', 'transfer', 'solution')), lesson_id
        assert len(lesson['units']) >= 3, lesson_id
        assert all(unit['blocks'] for unit in lesson['units']), lesson_id
        assert 'text' in lesson['steps'][0], lesson_id
        assert sum('text' in step for step in lesson['steps']) >= 3, lesson_id
    return notes


def read_knowledge(directory):
    data = {}
    for path in sorted(directory.glob('ch*.txt')):
        current = None
        for line_number, line in enumerate(path.read_text(encoding='utf-8').splitlines(), 1):
            line = line.strip()
            if not line:
                continue
            if line.startswith('# '):
                lesson_id = line[2:].strip()
                assert lesson_id not in data, (path.name, line_number, lesson_id)
                current = {'points': [], 'mustFormulas': []}
                data[lesson_id] = current
                continue
            assert current is not None, (path.name, line_number, line)
            kind = line[0]
            if kind == 'P':
                assert line.count('|') == 2, (path.name, line_number, line)
                parts = line.split('|', 2)
                assert len(parts) == 3 and parts[0].strip() == 'P', (path.name, line_number, line)
                title, text = parts[1].strip(), parts[2].strip()
                assert title and text and '|' not in title, (path.name, line_number, line)
                current['points'].append({'title': title, 'text': text})
            elif kind == 'F':
                assert line.count('|') == 3, (path.name, line_number, line)
                parts = line.split('|', 3)
                assert len(parts) == 4 and parts[0].strip() == 'F', (path.name, line_number, line)
                name, latex, note = (p.strip() for p in parts[1:])
                assert name and latex and note not in ('...', '…'), (path.name, line_number, line)
                assert '\\' in latex or latex.isascii(), (path.name, line_number, line)
                current['mustFormulas'].append({'name': name, 'latex': latex, 'note': note})
            else:
                raise AssertionError((path.name, line_number, line))
    for lesson_id, entry in data.items():
        assert len(entry['points']) >= 3, (lesson_id, 'points', len(entry['points']))
        assert len(entry['mustFormulas']) >= 3, (lesson_id, 'mustFormulas', len(entry['mustFormulas']))
    return data


def read_textbook(directory):
    data = {}
    for path in sorted(directory.glob('ch*.txt')):
        current = None
        example = None
        for line_number, line in enumerate(path.read_text(encoding='utf-8').splitlines(), 1):
            line = line.strip()
            if not line:
                continue
            if line.startswith('# '):
                lesson_id = line[2:].strip()
                assert lesson_id not in data, (path.name, line_number, lesson_id)
                current = {'textbookExamples': []}
                data[lesson_id] = current
                example = None
                continue
            assert current is not None, (path.name, line_number, line)
            kind = line[0]
            if kind == 'E':
                assert line.count('|') == 2, (path.name, line_number, line)
                parts = line.split('|', 2)
                assert parts[0].strip() == 'E', (path.name, line_number, line)
                title, problem = parts[1].strip(), parts[2].strip()
                assert title and problem, (path.name, line_number, line)
                example = {'title': title, 'problem': problem, 'solution': []}
                current['textbookExamples'].append(example)
            elif kind in ('S', 'M'):
                assert example is not None, (path.name, line_number, line)
                assert line.count('|') == 1, (path.name, line_number, line)
                parts = line.split('|', 1)
                body = parts[1].strip()
                assert body, (path.name, line_number, line)
                if kind == 'S':
                    example['solution'].append({'text': body})
                else:
                    example['solution'].append({'formula': body})
            else:
                raise AssertionError((path.name, line_number, line))
    for lesson_id, entry in data.items():
        examples = entry['textbookExamples']
        assert len(examples) >= 2, (lesson_id, 'textbookExamples', len(examples))
        for ex in examples:
            assert ex['title'] and ex['problem'] and len(ex['solution']) >= 2, (lesson_id, ex['title'])
            assert sum('text' in block for block in ex['solution']) >= 1, (lesson_id, ex['title'])
    return data


teaching = read_teaching_notes(root/'scripts/expanded-lessons.txt')
for line in (root/'scripts/course.txt').read_text().splitlines():
 if not line:continue
 if line.startswith('#'): ch=int(line[1:]);continue
 p=line.split('|')
 assert len(p)==13,(ch,p[0],len(p))
 title,intro,key,formula,example,steps,pitfall,question,options,explain,fill,answer,fexplain=p
 chapter=chapters[ch-1]; num=len(chapter['lessons'])+1; lid=f'{ch}-{num}'
 opts=options.split(';'); assert len(opts)==4
 shift=(ch+num)%4; opts=opts[shift:]+opts[:shift]; correct=(-shift)%4
 lesson=dict(id=lid,chapter=ch,number=num,title=title,intro=intro,key=key,formula=formula,example=example,steps=steps.split('~'),pitfall=pitfall,optional=num in optional.get(ch,[]),minutes=10+(num%4)*2,quiz=[dict(id=lid+'-c',type='choice',prompt=question,options=opts,correct=correct,explain=explain),dict(id=lid+'-f',type='fill',prompt=fill,answers=answer.split(';'),explain=fexplain)])
 if ch>=7:
  lesson['teaching'] = teaching.pop(lid)
 lessons.append(lesson); chapter['lessons'].append(lid)
assert [len(c['lessons']) for c in chapters]==[10,5,8,5,5,3,10,6,10,5,7,8]
assert not teaching, tuple(teaching)
lectures = read_lecture_notes(root/'scripts/lectures')
assert set(lectures) == {l['id'] for l in lessons}, (set(lectures) ^ {l['id'] for l in lessons})
for l in lessons:
    lecture = lectures[l['id']]
    if l.get('teaching'):
        l['teaching']['units'].extend(lecture['units'])
    else:
        for key in ('goal', 'example', 'transfer'):
            assert lecture.get(key), (l['id'], key)
        assert len(lecture['units']) >= 5, (l['id'], 'lecture units')
        assert sum('text' in step for step in lecture['steps']) >= 2, (l['id'], 'steps')
        assert 'text' in lecture['solution'][0] and len(lecture['solution']) >= 2, (l['id'], 'solution')
        l['teaching'] = lecture

knowledge = read_knowledge(root/'scripts/knowledge')
assert set(knowledge) == {l['id'] for l in lessons}, (set(knowledge) ^ {l['id'] for l in lessons})
for l in lessons:
    entry = knowledge[l['id']]
    l['points'] = entry['points']
    l['mustFormulas'] = entry['mustFormulas']
textbook = read_textbook(root/'scripts/textbook')
assert set(textbook) == {l['id'] for l in lessons}, (set(textbook) ^ {l['id'] for l in lessons})
for l in lessons:
    l['textbookExamples'] = textbook[l['id']]['textbookExamples']
assert len({l['id'] for l in lessons}) == len(lessons)

# ── 配套视频：B 站「一高数」高等数学（上/下）合集 ──
video_meta={v['bvid']:v for v in json.loads((root/'scripts/video-meta.json').read_text(encoding='utf-8'))}
by_id={l['id']:l for l in lessons}
extras=[]
used=set()
for line in (root/'scripts/videos.txt').read_text(encoding='utf-8').splitlines():
    line=line.strip()
    if not line or line.startswith('#'): continue
    parts=[p.strip() for p in line.split('|')]
    assert len(parts)==3,(line,parts)
    target,bvid,note=parts
    assert bvid in video_meta, bvid
    m=video_meta[bvid]
    cover=f'assets/videos/{bvid}.webp'
    assert (root/'dist'/cover).is_file(), f'missing cover {cover}; run python scripts/fetch-covers.py'
    item=dict(bvid=bvid,title=m['title'],duration=int(m['duration']),pic=cover,note=note)
    if target=='extra':
        extras.append(item)
    else:
        assert target in by_id, target
        by_id[target].setdefault('videos',[]).append(item)
    used.add(bvid)
assert used==set(video_meta),(set(video_meta)-used)
assert extras, 'extras missing'

(root/'dist/data.js').write_text('window.COURSE='+json.dumps(dict(chapters=chapters,lessons=lessons,extras=extras),ensure_ascii=False)+';\n')
mapped=sum(1 for l in lessons if l.get('videos'))
point_count=sum(len(l['points']) for l in lessons)
formula_count=sum(len(l['mustFormulas']) for l in lessons)
textbook_count=sum(len(l['textbookExamples']) for l in lessons)
lecture_chars=sum(len((b.get('text') or b.get('formula') or '')) for l in lessons for u in l['teaching']['units'] for b in u['blocks']) + sum(len(step.get('text') or step.get('formula') or '') for l in lessons for step in l['teaching']['steps'] + l['teaching']['solution'])
print(f'Built {len(chapters)} chapters, {len(lessons)} lessons, {len(lessons)*2} exercises, {point_count} knowledge points, {formula_count} must-know formulas, {textbook_count} textbook examples, {lecture_chars} lecture chars, {mapped} lessons with videos, {len(used)} videos ({len(extras)} extras)')
