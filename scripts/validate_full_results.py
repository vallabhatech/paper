"""Recompute the imported run's metrics and check partition/aggregation consistency.

Requires pandas, numpy and scikit-learn. Does not train models or reconstruct
unexported bootstrap draws.
"""
from pathlib import Path
import json
import numpy as np
import pandas as pd
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score, roc_auc_score, confusion_matrix

root = Path(__file__).resolve().parents[1]
p = root / 'experiments/ffpp-c23-full-20261222'
cfg = json.loads((p/'config.json').read_text())
manifest = pd.read_csv(p/'manifest.csv')
assert len(manifest) == cfg['actual_frames'] == 49990
assert manifest.video_id.nunique() == cfg['actual_videos'] == 4999
assert manifest.groupby('video_id').size().eq(10).all()
assert manifest.groupby('source_pair').split.nunique().eq(1).all()
assert not manifest.duplicated(['video_id', 'frame']).any()
dist = pd.read_csv(p/'paper_dataset_distribution.csv')
dist['label'] = dist.label.map({'Real': 0, 'Fake': 1})
actual = manifest.groupby(['split','label','method']).agg(videos=('video_id','nunique'),frames=('frame','size')).sort_index()
pd.testing.assert_frame_equal(actual, dist.set_index(['split','label','method']).sort_index(),check_dtype=False)
test = manifest[manifest.split=='test']
comparison = pd.read_csv(p/'comparison.csv').set_index('model')
family = pd.read_csv(p/'paper_per_manipulation.csv')
metrics = dict(accuracy=accuracy_score,precision=precision_score,recall=recall_score,f1=f1_score)
for model in ('xception','xception_cbam'):
    v = pd.read_csv(p/f'{model}_video_predictions.csv').set_index('video_id').sort_index()
    f = pd.read_csv(p/f'{model}_frame_predictions.csv')
    assert len(v)==699 and len(f)==6990 and v.index.is_unique
    assert not f.duplicated(['video_id','frame']).any()
    expected=test[['video_id','frame','label','method','source_pair']].sort_values(['video_id','frame']).reset_index(drop=True)
    observed=f[expected.columns].sort_values(['video_id','frame']).reset_index(drop=True)
    pd.testing.assert_frame_equal(expected,observed)
    pd.testing.assert_frame_equal(v[['label','method','source_pair']],test.drop_duplicates('video_id').set_index('video_id')[['label','method','source_pair']].sort_index())
    np.testing.assert_allclose(f.groupby('video_id').prob.mean().sort_index(),v.prob,atol=1e-7)
    assert f.prob.between(0,1).all() and v.prob.between(0,1).all()
    y=v.label; pred=(v.prob>=cfg['threshold']).astype(int)
    scores={k:fun(y,pred) for k,fun in metrics.items()}
    scores['roc_auc']=roc_auc_score(y,v.prob)
    scores['frame_auc']=roc_auc_score(f.label,f.prob)
    scores.update(zip(('tn','fp','fn','tp'),confusion_matrix(y,pred).ravel()))
    for k,value in scores.items():np.testing.assert_allclose(value,comparison.loc[model,k],atol=1e-12)
    for _,row in family[family.model==model].iterrows():
        sub=v[(v.method=='original')|(v.method==row.method)]
        for k,fun in metrics.items():np.testing.assert_allclose(fun(sub.label,sub.prob>=.5),row[k],atol=1e-12)
        np.testing.assert_allclose(roc_auc_score(sub.label,sub.prob),row.roc_auc,atol=1e-12)
    print(model, scores)
print('PASS: counts, source-pair separation, frame/video alignment, mean aggregation, overall and per-family metrics.')
