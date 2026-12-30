import csv, math
import numpy as np
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import roc_auc_score, brier_score_loss, average_precision_score
from statistics import NormalDist

def power(p,delta):
    mid=p+delta/2
    z=NormalDist().inv_cdf
    return math.ceil(((z(.975)*math.sqrt(2*mid*(1-mid))+z(.8)*math.sqrt(p*(1-p)+(p+delta)*(1-p-delta)))/delta)**2)

def run(db,root):
    def sample(cut):
        return np.array(db.execute((root/'features.sql').read_text(),{'cut':cut}).fetchall())
    tr,te=sample('2011-05-31'),sample('2011-08-31')
    x,y=np.log1p(tr[:,:3]),tr[:,3]
    z,t=np.log1p(te[:,:3]),te[:,3]
    models={'Train prior':np.full(len(t),y.mean()),
            'Recency only':LogisticRegression().fit(x[:,:1],y).predict_proba(z[:,:1])[:,1],
            'Logistic RFM':LogisticRegression().fit(x,y).predict_proba(z)[:,1],
            'Random forest':RandomForestClassifier(n_estimators=300,min_samples_leaf=30,random_state=42).fit(x,y).predict_proba(z)[:,1]}
    def save(name,head,rows):
        with (root/name).open('w',newline='') as f:
            w=csv.writer(f);w.writerow(head.split());w.writerows(rows)
        print(name,rows)
    scores=[[k,round(roc_auc_score(t,p),4),round(average_precision_score(t,p),4),round(brier_score_loss(t,p),4)] for k,p in models.items()]
    save('models.csv','model auc ap brier',scores)
    threshold=np.median(tr[:,2])
    def groups(a):
        return np.array([('Recent' if r<=30 else 'Lapsed')+(' repeat' if f>=2 else ' single')+(' high' if m>=threshold else ' low') for r,f,m in a[:,:3]])
    before,after=groups(tr),groups(te)
    forecast=np.zeros(len(te))
    segments=[]
    for group in sorted(set(after)):
        mask=after==group
        forecast[mask]=tr[before==group,4].mean()
        segments.append([group,int(mask.sum()),int(t[mask].sum()),round(forecast[mask][0],2),round(te[mask,4].mean(),2)])
    save('segments.csv','segment buyers inactive predicted_gbp observed_gbp',segments)
    print('train,test,inactive,median,MAE,baseline MAE',len(tr),len(te),sum(t),threshold,np.abs(forecast-te[:,4]).mean(),np.abs(tr[:,4].mean()-te[:,4]).mean())
    p=639/(2432-352)
    save('experiment.csv','lift_pp per_arm profit_per_1000_gbp',[[i,power(p,i/100),i*10*15-500] for i in [1,3,5,8,10]])
    with (root/'experiment.csv').open() as f:
        plan=[list(map(int,r)) for r in list(csv.reader(f))[1:]]
    # Illustrative finite-horizon contribution, conditional on quarterly continuation.
    save('value.csv','segment quarterly_retention contribution_4q_gbp',[
        [s,q,round(v*.30*sum((q/100/1.02)**j for j in range(4)),2)]
        for s,n,l,v,a in segments for q in (50,70,90)])
    return dict(models=scores,segments=segments,plan=plan)
