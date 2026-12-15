"""Only invented in-memory data and temporary synthetic exports; no real pack."""
import copy
import contextlib
import importlib.util
import io
import json
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT))
import offline_day28 as offline
from test_run_t3 import fake_seq

spec=importlib.util.spec_from_file_location('health',ROOT/'src/tinh-nang/track_health.py')
health=importlib.util.module_from_spec(spec)
spec.loader.exec_module(health)


def sample():
    types=['id']*18+['miss']*14+['size']*5+['fp']*2+['cls']
    return dict(group_code='NHOM47',version='v2',iou=.3,
                sample=[f'01-{t}-L{1000+i}-0' for i,t in enumerate(types)])


def triage():
    return [dict(ep=e,root_cause='MDL',evidence='GIẢ LẬP: đã đối chiếu 20 điểm; cần kiểm thêm nhãn và gap.')
            for e in sample()['sample']]


def fix(op='set_class',track='1',a1='2',a2='',a3='',a4='',seq='sequence_01'):
    return dict(op=op,seq=seq,track=track,a1=a1,a2=a2,a3=a3,a4=a4)


class OfflineTests(unittest.TestCase):
    def states(self):return {'sequence_01':dict(n_frames=6,tracks={1:{0,1,2},2:{3,4,5}})}

    def test_valid_fixed_sample(self):self.assertEqual(len(offline.sample_ids(sample())),40)

    def test_wrong_sample_metadata_or_duplicates(self):
        for field,value in [('group_code','OTHER'),('version','v1'),('iou',.5),('sample',['bad']*40)]:
            s=sample();s[field]=value
            with self.subTest(field=field),self.assertRaises(ValueError):offline.sample_ids(s)

    def test_valid_triage_and_distribution(self):
        result=offline.check_triage(triage(),sample())
        self.assertFalse(result['errors']);self.assertEqual(result['valid'],40)
        self.assertEqual(result['causes']['MDL'],40)  # synthetic, not a label recommendation

    def test_duplicate_missing_outside_numeric_and_cause(self):
        items=triage();items[1]=copy.deepcopy(items[0]);items[2]['ep']='05-fp-P9999-5'
        items[3]['evidence']='không có số';items[4]['root_cause']='AUTO'
        errors=offline.check_triage(items,sample())['errors']
        for code in ['duplicate_episode','missing_episode','outside_fixed_sample','evidence_without_number','invalid_cause']:
            self.assertIn(code,errors)

    def test_unhashable_untrusted_fields_do_not_crash(self):
        items=triage();items[0]['ep']=[];items[1]['root_cause']={}
        self.assertTrue(offline.check_triage(items,sample())['errors'])

    def test_ambiguous_evidence_requires_discriminating_measure(self):
        items=triage();items[0]['evidence']='Mã tạm MDL hoặc LBL, có 20 điểm trong hộp.'
        self.assertIn('ambiguous_without_discriminating_check',offline.check_triage(items,sample())['errors'])
        items[0]['evidence']+=' Cần đo độ ổn định nhãn ở hai frame lân cận.'
        self.assertFalse(offline.check_triage(items,sample())['errors'])

    def test_empty_or_short_triage(self):
        self.assertEqual(offline.check_triage([],sample())['missing'],40)
        self.assertTrue(offline.check_triage({},sample())['errors'])

    def test_all_fix_operations_and_input_unchanged(self):
        state=self.states();before=copy.deepcopy(state)
        rows=[fix('set_size',a1='4',a2='2',a3='1.5'),fix('set_yaw',a1='1',a2='3.14'),fix(),
              fix('merge',a1='2'),fix('split',a1='3'),fix('set_class',track='30005',a1='3'),
              fix('delete_label',track='30005',a1='3',a2='5')]
        result=offline.check_fixes(rows,state)
        self.assertFalse(result['errors']);self.assertEqual(result['valid'],7);self.assertEqual(state,before)

    def test_order_dependence_merge_then_missing_id(self):
        result=offline.check_fixes([fix('merge',a1='2'),fix(track='2')],self.states())
        self.assertEqual(result['errors'][0]['row'],2)

    def test_delete_then_yaw_missing_frame(self):
        result=offline.check_fixes([fix('delete_label',a1='1'),fix('set_yaw',a1='1',a2='0')],self.states())
        self.assertEqual(result['errors'][0]['code'],'yaw_frame_not_on_track')

    def test_merge_overlap_and_split_boundaries(self):
        state=self.states();state['sequence_01']['tracks'][2].add(1)
        self.assertTrue(offline.check_fixes([fix('merge',a1='2')],state)['errors'])
        self.assertTrue(offline.check_fixes([fix('split',a1='0')],state)['errors'])

    def test_generated_id_collision(self):
        state=self.states();state['sequence_01']['tracks'][30001]={5}
        result=offline.check_fixes([fix('split',a1='1')],state)
        self.assertIn('collision',result['errors'][0]['code'])

    def test_30_limit_and_header_schema(self):
        self.assertFalse(offline.check_fixes([fix()]*30,self.states())['errors'])
        self.assertEqual(offline.check_fixes([fix()]*31,self.states())['errors'][0]['code'],'over_30_operations')
        self.assertTrue(offline.check_fixes([{'op':'set_class'}],self.states())['errors'])

    def test_bounds_nan_extra_args_and_safe_integer(self):
        rows=[fix('set_size',a1='0',a2='2',a3='1'),fix('set_size',a1='26',a2='2',a3='1'),
              fix('set_yaw',a1='1',a2='nan'),fix('set_yaw',a1='1',a2='7'),
              fix('set_class',a1='6'),fix('set_class',a1='2',a4='1'),fix(track=str(2**53)),
              fix('delete_label',a1='5',a2='0')]
        self.assertEqual(len(offline.check_fixes(rows,self.states())['errors']),len(rows))

    def test_empty_fix_file_does_not_claim_human_quality(self):
        result=offline.check_fixes([],self.states())
        self.assertFalse(result['errors']);self.assertEqual(result['human_lidar_verification'],'not_checked')

    def test_health_synthetic_known_flags_and_wrapped_yaw(self):
        findings=health.monitor(health.synthetic())
        _,counts=health.report([('SYNTHETIC',findings)],True)
        self.assertEqual(counts,dict(tracks=3,flagged=2,size_jump=1,yaw_jump=1,missing_frame_interval=1,id_switch=1))
        self.assertAlmostEqual(findings[1]['max_wrapped_yaw'],2)
        self.assertEqual(findings[1]['yaw_jump'],0)

    def test_health_demo_never_loads_pack(self):
        with patch.object(health,'load_seq',side_effect=AssertionError('pack forbidden')):
            self.assertEqual(len(health.monitor(health.synthetic())),3)

    def test_review_preserves_ids_unassigned_causes_and_balanced_roles(self):
        s=sample();seq=fake_seq();catalog=[]
        for ep in s['sample']:
            catalog.append(dict(ep=ep,seq=seq['name'],type=ep.split('-')[1],side='L',track=700,
                                f0=0,f1=0,frames=[0],n_frames=1,pts_med=0,dist=0))
        items=offline.make_review_items(s,catalog,{seq['name']:seq})
        self.assertEqual({i['ep'] for i in items},set(s['sample']))
        self.assertTrue(all(i['root_cause']==i['evidence']=='' for i in items))
        for role in ('P1','P2','P3','P4'):
            self.assertEqual(sum(i['owner']==role for i in items),10)
            self.assertEqual(sum(i['peer']==role for i in items),10)
        self.assertTrue(all(i['peer']!=i['owner'] for i in items))

    def test_review_html_escapes_script_end_and_no_network(self):
        page=offline.review_html([dict(ep='</script><script>alert(1)</script>')],'synthetic_hash')
        self.assertNotIn('</script><script>alert',page)
        self.assertIn("connect-src 'none'",page)
        self.assertIn('root_cause',page)

    def test_paired_offline_review_uses_same_gt_and_no_fp_denominator(self):
        import numpy as np
        s=sample();seq=fake_seq()
        seq['_lab_hit_v1']=np.ones(8,dtype=bool)
        seq['_lab_hit_v2']=np.zeros(8,dtype=bool)
        seq['_pred_to_gt']=np.full(8,-1,int)
        catalog=[]
        for i,ep in enumerate(s['sample']):
            catalog.append(dict(ep=ep,seq=seq['name'],type='miss' if i else 'fp',side='L' if i else 'P',
                                track=700 if i else 1700,f0=0,f1=0,frames=[0],n_frames=1,pts_med=1,dist=1))
        items=offline.make_review_items(s,catalog,{seq['name']:seq})
        label=next(e for e in items if e['side']=='L')['paired_same_gt']
        pred=next(e for e in items if e['side']=='P')['paired_same_gt']
        self.assertEqual(label,dict(gt=1,tp_v1=1,tp_v2=0,lost=1,gained=0))
        self.assertEqual(pred['gt'],0);self.assertIn('note',pred)

    def test_generated_review_javascript_parses(self):
        if not shutil.which('node'):self.skipTest('Node not installed')
        page=offline.review_html([], 'SYNTHETIC_HASH')
        script=re.search(r'<script>(.*?)</script>',page,re.S)[1]
        result=subprocess.run(['node','--check','-'],input=script,text=True,encoding='utf-8',capture_output=True)
        self.assertEqual(result.returncode,0,result.stderr)

    def test_browser_review_export_and_edit_resets_confirmation(self):
        browser=Path(r'C:\Program Files\Google\Chrome\Application\chrome.exe')
        if not browser.is_file():self.skipTest('Chrome not installed')
        items=[dict(ep=e,position=i,owner=f'P{i%4+1}',peer=f'P{(i+3)%4+1}',review_reasons=[],
                    questions=offline.QUESTIONS,root_cause='',evidence='') for i,e in enumerate(sample()['sample'])]
        audit_script='''<script>
window.alert=m=>{window.lastAlert=m};window.download=(name,data)=>{window.saved={name,data}};
document.querySelector('#export').click();const blockedEmpty=!!window.lastAlert&&!window.saved;
for(let i=0;i<40;i++){
 const code=document.querySelector(`[data-code="${i}"]`);code.value='MDL';code.dispatchEvent(new Event('change'));
 const ev=document.querySelector(`[data-ev="${i}"]`);ev.value='SYNTHETIC: đã kiểm 20 điểm, cần đo nhãn lân cận.';ev.dispatchEvent(new Event('input'));
 for(const kind of ['ok','peer']){const box=document.querySelector(`[data-${kind}="${i}"]`);box.checked=true;box.dispatchEvent(new Event('change'))}
}
document.querySelector('#export').click();const exported=window.saved?.data.length===40;
const officialKeys=window.saved?.data.every(e=>Object.keys(e).sort().join(',')==='ep,evidence,root_cause');
const ev=document.querySelector('[data-ev="0"]');ev.value+=' EDIT';ev.dispatchEvent(new Event('input'));
const reset=!items[0].checked&&!items[0].peer_checked;window.saved=null;document.querySelector('#export').click();
document.body.setAttribute('data-synthetic-test',JSON.stringify({blockedEmpty,exported,officialKeys,reset,blockedAfterEdit:window.saved===null}));
</script>'''
        page=offline.review_html(items,'SYNTHETIC_ONLY').replace('</html>',audit_script+'</html>')
        with tempfile.TemporaryDirectory(prefix='day28_synthetic_browser_') as tmp:
            path=Path(tmp)/'review.html';path.write_text(page,encoding='utf-8')
            result=subprocess.run([str(browser),'--headless','--disable-gpu','--disable-background-networking',
                '--no-first-run',f'--user-data-dir={Path(tmp)/"profile"}','--dump-dom',path.as_uri()],
                text=True,encoding='utf-8',capture_output=True,timeout=40)
            import html
            match=re.search(r'data-synthetic-test="(.*?)"',result.stdout)
            self.assertIsNotNone(match,'Synthetic browser test did not complete')
            self.assertTrue(all(json.loads(html.unescape(match[1])).values()))

    def test_fixes_parity_with_official_ui_on_synthetic_sequence(self):
        if not shutil.which('node'):self.skipTest('Node not installed')
        source=(ROOT/'error_triage.html').read_text(encoding='utf-8')
        js=source[source.index('const fixNumber ='):source.index('function renderFixes')]
        # Include only public validation functions; provide an invented D/idx.
        rows=[fix('merge',a1='2'),fix('split',a1='3'),fix('set_yaw',track='30002',a1='4',a2='0'),fix(track='2')]
        setup="const MAX_FIX=30,SPLIT_ID_BASE=30000;const OPS="+json.dumps(list(offline.OPS))+";const D={seqs:{sequence_01:{n_frames:6}}};const idx=s=>({labTr:new Map([[1,[0,1,2]],[2,[3,4,5]]]),predTr:new Map()});\n"
        code=setup+js+'\nprocess.stdout.write(JSON.stringify(checkFixRows('+json.dumps(rows)+')));'
        process=subprocess.run(['node','-'],input=code,text=True,encoding='utf-8',capture_output=True)
        self.assertEqual(process.returncode,0,process.stderr)
        ui=json.loads(process.stdout);python=offline.check_fixes(rows,self.states())
        self.assertEqual([i+1 for i,r in enumerate(ui) if r['errors']], [r['row'] for r in python['errors']])
        self.assertEqual(ui[1]['newId'],30002)

    def test_browser_role_filters_keep_whole_sample_and_report_missing_work(self):
        browser=Path(r'C:\Program Files\Google\Chrome\Application\chrome.exe')
        if not browser.is_file():self.skipTest('Chrome not installed')
        # Reverse priority order: filters must follow original ownership, not card index.
        items=[dict(ep=e,position=i,owner=f'P{i%4+1}',peer=f'P{(i+3)%4+1}',review_reasons=[],
                    questions=offline.QUESTIONS,root_cause='MDL',evidence='SYNTHETIC: kiểm 20 điểm.')
               for i,e in reversed(list(enumerate(sample()['sample'])))]
        audit_script='''<script>
window.alert=m=>{window.lastAlert=m};window.download=(name,data)=>{window.saved={name,data}};
const visible=()=>Array.from(document.querySelectorAll('[data-item]')).filter(e=>!e.hidden);
const choose=(id,value)=>{const el=document.querySelector('#'+id);el.value=value;el.dispatchEvent(new Event('change'))};
const check=(kind,index)=>{const el=document.querySelector(`[data-${kind}="${index}"]`);el.checked=true;el.dispatchEvent(new Event('change'))};
const start40=visible().length===40;
choose('role','P2');const own=visible();const owner10=own.length===10&&own.every(c=>items[+c.dataset.item].owner==='P2');
check('ok',+own[0].dataset.item);
const pending=document.querySelector('#pending');pending.checked=true;pending.dispatchEvent(new Event('change'));
const remainingOwn9=visible().length===9;
choose('work','peer');const peer=visible();const peer10=peer.length===10&&peer.every(c=>items[+c.dataset.item].peer==='P2'&&items[+c.dataset.item].owner==='P3');
for(const card of peer.slice(0,2)){check('ok',+card.dataset.item);check('peer',+card.dataset.item)}
const remainingPeer8=visible().length===8;
const progress=document.querySelector('#progress').rows[1].textContent;
const correctProgress=progress.includes('1/10')&&progress.includes('2/10')&&progress.includes('Phụ trách: 9; phản biện: 3');
const changed=+peer[0].dataset.item,ev=document.querySelector(`[data-ev="${changed}"]`);ev.value+=' EDIT';ev.dispatchEvent(new Event('input'));
const editedReturns=visible().length===9&&!items[changed].checked&&!items[changed].peer_checked;
document.querySelector('#draft').click();const fullDraft=window.saved?.data.length===40&&new Set(window.saved.data.map(e=>e.ep)).size===40;
window.saved=null;document.querySelector('#export').click();const wholeSampleGate=!!window.lastAlert&&window.saved===null;
choose('role','');pending.checked=false;pending.dispatchEvent(new Event('change'));
const restored40=visible().length===40;
document.body.setAttribute('data-filter-test',JSON.stringify({start40,owner10,remainingOwn9,peer10,remainingPeer8,correctProgress,editedReturns,fullDraft,wholeSampleGate,restored40}));
</script>'''
        page=offline.review_html(items,'SYNTHETIC_ONLY').replace('</html>',audit_script+'</html>')
        with tempfile.TemporaryDirectory(prefix='day28_synthetic_filters_') as tmp:
            path=Path(tmp)/'review.html';path.write_text(page,encoding='utf-8')
            result=subprocess.run([str(browser),'--headless','--disable-gpu','--disable-background-networking',
                '--no-first-run',f'--user-data-dir={Path(tmp)/"profile"}','--dump-dom',path.as_uri()],
                text=True,encoding='utf-8',capture_output=True,timeout=40)
            import html
            match=re.search(r'data-filter-test="(.*?)"',result.stdout)
            self.assertIsNotNone(match,'Synthetic browser filter test did not complete')
            checks=json.loads(html.unescape(match[1]))
            self.assertTrue(all(checks.values()),checks)

    def test_triage_only_cli_does_not_load_pack_or_read_fixes(self):
        with tempfile.TemporaryDirectory(prefix='day28_synthetic_') as tmp:
            root=Path(tmp)
            sample_path=root/'sample.json';triage_path=root/'triage.json';out=root/'summary.md'
            sample_path.write_text(json.dumps(sample()),encoding='utf-8')
            triage_path.write_text(json.dumps(triage()),encoding='utf-8')
            with patch.object(offline,'load_seq',side_effect=AssertionError('pack forbidden')),contextlib.redirect_stdout(io.StringIO()):
                status=offline.main(['check','--only','triage','--sample',str(sample_path),'--triage',str(triage_path),'--fixes',str(root/'NONEXISTENT.csv'),'--out',str(out)])
            self.assertEqual(status,0)
            result=out.read_text(encoding='utf-8')
            self.assertIn('40/40',result);self.assertNotIn(sample()['sample'][0],result)
            self.assertIn('T5: chưa kiểm',result)

    def test_cli_never_overwrites_fixed_sample(self):
        with tempfile.TemporaryDirectory(prefix='day28_synthetic_') as tmp:
            path=Path(tmp)/'sample.json'
            content=json.dumps(sample());path.write_text(content,encoding='utf-8')
            with contextlib.redirect_stdout(io.StringIO()):
                status=offline.main(['check','--only','triage','--sample',str(path),'--out',str(path)])
            self.assertEqual(status,2);self.assertEqual(path.read_text(encoding='utf-8'),content)

    def test_apply_draft_preserves_answers_but_resets_human_checks(self):
        items=[dict(ep=ep,checked=True,peer_checked=True) for ep in sample()['sample']]
        answers=triage()
        for answer in answers:answer.update(checked=True,peer_checked=True)
        result=offline.apply_draft(items,answers,sample())
        self.assertEqual(len(result),40)
        self.assertTrue(all(r['root_cause']=='MDL' and r['evidence'] for r in result))
        self.assertTrue(all(not r['checked'] and not r['peer_checked'] for r in result))

    def test_apply_draft_rejects_incomplete_or_wrong_queue(self):
        items=[dict(ep=ep) for ep in sample()['sample']]
        with self.assertRaises(ValueError):offline.apply_draft(items,triage()[:-1],sample())
        with self.assertRaises(ValueError):offline.apply_draft(items[:-1],triage(),sample())


if __name__=='__main__':unittest.main()
