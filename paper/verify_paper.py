"""Artifact and conditional-arithmetic checks; not empirical validation."""
from pathlib import Path
import hashlib, json, math, re, sys
import fitz

HERE=Path(__file__).resolve().parent
ROOT=HERE.parent
sys.path.insert(0,str(ROOT/'src'))
CASE=ROOT/'cases/discovery-loop/2026-12-08'
PDF=ROOT/'output/pdf/startup-investment-framework.pdf'

def main():
    md=(HERE/'paper.md').read_text(encoding='utf8')
    data=json.loads((CASE/'reverse_hurdles.json').read_text(encoding='utf8'))
    evidence=json.loads((CASE/'evidence.json').read_text(encoding='utf8'))
    rows=data['hurdle_grid'];receipts=data['same_exit_different_entry']
    assert len(rows)==36 and len(receipts)==3
    assert data['probabilities'] is None
    assert data['provenance']['engine_sha256']==hashlib.sha256((ROOT/'src/investment_model.py').read_bytes()).hexdigest()
    assert all(v is None for v in evidence['unresolved'].values())
    assert all(abs(row['npv_residual_check'])<1e-7 for row in rows)
    for row in rows:
        v=row['hypothetical_entry_post_money_usd'];r=row['annual_hurdle'];t=row['years'];d=row['ownership_retained_fraction']
        assert math.isclose(row['required_distributable_exit_equity_usd'],v*(1+r)**t/d,rel_tol=1e-12)
    monotonic=0
    fields=['hypothetical_entry_post_money_usd','years','annual_hurdle','ownership_retained_fraction']
    for a in rows:
        for b in rows:
            changed=[k for k in fields if a[k]!=b[k]]
            if len(changed)!=1:continue
            k=changed[0]
            if a[k]>=b[k]:continue
            va=a['required_distributable_exit_equity_usd'];vb=b['required_distributable_exit_equity_usd']
            assert (va>vb) if k=='ownership_retained_fraction' else (va<vb)
            monotonic+=1
    for entry in (10,25,50):
        values=[entry*1.25**5/d for d in (1,.7,.5)]
        assert f'| {entry} | '+' | '.join(f'{x:.2f}' for x in values)+' |' in md
    for row in receipts:
        entry=row['hypothetical_entry_post_money_usd']/1e9
        assert math.isclose(row['annual_irr'],row['gross_moic']**.2-1,abs_tol=1e-12)
    synthetic=json.loads((ROOT/'results/scenario_results.json').read_text())
    labels=['Weak demand / 16','Base sale / 60','Strong sale / 60','No exit / 60']
    for label,row in zip(labels,synthetic['scenarios']):
        numbers=[row[k]/1000 for k in ['cash_outflows','cash_receipts','cash_only_npv','unrealized_equity_mark']]
        expected='| '+label+' | '+' | '.join(f'{v:,.2f}' for v in numbers)+' |'
        assert expected in md,expected
    theory=json.loads((ROOT/'registry/theory_processes.json').read_text())
    assert len(theory['groups'])==12
    assert sum(len(g['processes']) for g in theory['groups'])==39
    assert sum(len(g['measurement_leaves']) for g in theory['groups'])==42
    assert theory['source_sha256']==hashlib.sha256((ROOT/'startup-investment-framework-v0.1.md').read_bytes()).hexdigest()
    assert theory['source_sha256']=='decc1ae822d93986cb165fed7c29d099131cb844a0018d26f91e68fe8f7da9e3'
    assert set(theory['layer_outputs'])=={'seed','growth','harvest'}
    leaves={v['id'] for v in json.loads((ROOT/'registry/variables.json').read_text())}
    assert all(set(g['adapter_bindings'])<=leaves for g in theory['groups'])
    assert all(re.search(r'^### 4\.'+str(i)+r' ',md,re.M) for i in range(1,13))
    assert md.index('## 4. Decomposition')<md.index('## 8. Evaluation II: Discovery Loop')
    assert '**None of P1-P4 was executed in this study.**' in md
    figures=re.findall(r'!\[[^\]]*\]\(([^)]+)\)',md)
    assert len(figures)==4
    assert all((HERE/f).is_file() for f in figures)
    local_links=[x for x in re.findall(r'\]\(([^)]+)\)',md) if not x.startswith('http')]
    assert all((HERE/f).is_file() for f in local_links)
    bibliography=set(re.findall(r'^\[(\d+)\]',md,re.M))
    citations=set(re.findall(r'\[(\d+)\]',md))
    assert citations==bibliography==set(map(str,range(1,11)))
    inventory=json.loads((ROOT/'audit/SOURCE_INVENTORY.json').read_text(encoding='utf8'))
    assert inventory['inquiry_rows']==len(inventory['rows'])==89
    assert inventory['source_sha256']==theory['source_sha256']
    original_lines=(ROOT/inventory['source']).read_text(encoding='utf8').splitlines()
    assert all(original_lines[r['source_line']-1]==r['source_text'] for r in inventory['rows'])
    assert len({r['id'] for r in inventory['rows']})==89
    teaching=json.loads((ROOT/'cases/teaching-chain/results.json').read_text())
    from teaching_chain import run_chain
    reproduced=run_chain(json.loads((ROOT/'examples/synthetic_case.json').read_text()))
    assert reproduced=={k:v for k,v in teaching.items() if k!='provenance'}
    assert all(hashlib.sha256((ROOT/p).read_bytes()).hexdigest()==h for p,h in teaching['provenance'].items())
    assert teaching['output']['weighted'] is None
    for label,s,r in zip(['Baseline','Expensive variant','Revised variant'],teaching['inputs']['scenarios'],teaching['output']['scenarios']):
        expected=f"| {label} | {s['operating']['conversion']:.2f} | {r['end_month']} | {r['cash_receipts']:,.2f} | {r['cash_only_npv']:,.2f} |"
        assert expected in md,expected
    with fitz.open(PDF) as pdf:
        text='\n'.join(page.get_text() for page in pdf)
        metadata=json.dumps(pdf.metadata)
        assert len(pdf)>0 and all(len(page.get_text().strip())>100 for page in pdf)
        for word in ('Modeling Startup Investment','Kevin T.N','Epistemologist, Vietnam','305.18','43.60','6,200.55','References'):
            assert word in text,word
        assert '\ufffd' not in text and '\x00' not in text
        violations=[]
        for page in pdf:
            for block in page.get_text('dict')['blocks']:
                for line in block.get('lines',[]):
                    for span in line['spans']:
                        x0,y0,x1,y1=span['bbox']
                        if x0<61 or x1>pdf[0].rect.width-61 or y0<15 or y1>pdf[0].rect.height-15:
                            violations.append({'page':page.number+1,'text':span['text'],'bounds':span['bbox']})
        assert not violations,violations
        fonts={font[0]:font for page in pdf for font in page.get_fonts()}
        embedded=[]
        for xref,font in fonts.items():
            if font[2]=='TrueType':
                assert len(pdf.extract_font(xref)[3])>0
                embedded.append(font[3])
        assert len(embedded)>=3
        links=[l.get('uri') for page in pdf for l in page.get_links() if l.get('uri')]
        assert len(links)==9
        # Compare every prose paragraph's words; equations and author line are
        # intentionally formatted separately, tables are independently reconciled.
        def norm(s):return re.sub(r'\s+',' ',s.replace('\u00ad','')).strip()
        bodytext='\n'.join(page.get_text(clip=fitz.Rect(0,55,page.rect.width,page.rect.height-55)) for page in pdf)
        pdfplain=norm(bodytext)
        prose=0
        for block in md.split('\n\n'):
            if block.startswith(('#','![','|','$$','```','**Kevin','Epistemologist','8 December')):continue
            clean=re.sub(r'\[([^\]]+)\]\([^)]+\)',r'\1',block)
            clean=clean.replace('**','').replace('*','').replace('`','')
            if not clean.strip():continue
            assert norm(clean) in pdfplain,clean[:120]
            prose+=1
        scan=md+'\n'+text+'\n'+metadata+'\n'+'\n'.join(links)
        patterns=[r'(?<![A-Za-z])[A-Za-z]:[\\/]',r'file://',r'(?i)C:\\Users',r'(?i)\b(?:NMF|FMGM|PETEE?)\b',r'(?i)sk-[A-Za-z0-9_-]{20,}',r'gh[pousr]_[A-Za-z0-9]{20,}']
        for pattern in patterns:assert not re.search(pattern,scan),pattern
        result={'status':'PASS','pages':len(pdf),'prose_blocks_matched':prose,
            'hurdle_configurations':len(rows),'receipt_irr_checks':len(receipts),
            'original_theory_groups':12,'process_sketches':39,'illustrative_measurement_leaves':42,
            'source_inquiry_rows_preserved':89,'source_rows_are_atomic_variables':False,
            'teaching_chain_reproduced':True,'teaching_variants':3,'teaching_probabilities':None,
            'original_source_preserved':True,'measurement_protocols_executed':False,
            'synthetic_scenarios':len(synthetic['scenarios']),
            'monotonicity_comparisons':monotonic,'tables_reconciled':3,
            'figure_files':len(figures),'reference_links':len(links),'embedded_ttf_fonts':embedded,
            'text_bounds_violations':violations,'unresolved_values_remain_null':True,
            'company_case_probabilities_invented':False,
            'synthetic_weights':'explicitly authored demonstration assumptions',
            'publication_path_and_obvious_secret_scan':'PASS',
            'pdf_sha256':hashlib.sha256(PDF.read_bytes()).hexdigest(),
            'manuscript_sha256':hashlib.sha256((HERE/'paper.md').read_bytes()).hexdigest(),
            'visual_review':'See LAYOUT_REVIEW.md for final rendered-page review',
            'scope':'Arithmetic and artifact consistency only; not semantic completeness or empirical investment validation',
            'completeness_review':'audit/COMPLETENESS_REVIEW.md',
            'general_operational_implementation_complete':False,
            'empirically_validated':False}
    (HERE/'verification.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf8')
    print(json.dumps(result,indent=2))

if __name__=='__main__':main()
