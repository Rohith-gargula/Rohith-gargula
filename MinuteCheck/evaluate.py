from engine import ROOT, examples, train
from sklearn.metrics import classification_report

gold, notes = zip(*examples('holdout.txt'))
assert not set(notes).intersection(t for _, t in examples('train.txt'))
predicted = train().predict(notes)
print('Synthetic line classification only. Owner and date extraction excluded.')
print(classification_report(gold, predicted, digits=3, zero_division=0))
for i, (g, p, note) in enumerate(zip(gold, predicted, notes), 1):
    if g != p:
        print(f'{i}. Expected {g}, predicted {p} | {note}')
