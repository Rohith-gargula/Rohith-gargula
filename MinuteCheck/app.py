import csv
import hashlib
import io
from datetime import date

import pandas as pd
import streamlit as st
from engine import LABELS, ROOT, ask, draft, register, retrieve

st.set_page_config('MinuteCheck | Programme review', layout='wide')
st.markdown("""<style>
.block-container{max-width:1250px;padding-top:3rem}
[data-testid="stMetric"]{padding:14px 20px;background:#eff6f5;border-top:3px solid #08786d;border-radius:4px;color:#143a41}
[data-testid="stMetricValue"]{font-weight:600}
</style>""", unsafe_allow_html=True)
st.caption('MINUTECHECK    /    PROGRAMME OFFICE                                        •    ROHITH GOUD GARGULA')
st.title('Meeting review')
st.write('Check the labels against the source before sharing a weekly brief.')
with st.sidebar:
    st.header('Source notes')
    st.caption('Synthetic pilot • one statement per line. Use approved, non-sensitive text only.')
    up = st.file_uploader('Load plain text', type='txt')
    text = st.text_area('Minutes', (ROOT/'demo.txt').read_text(encoding='utf8'), height=310)
    if up:
        text = up.getvalue().decode('utf-8-sig', errors='replace')
        st.info('Uploaded notes take priority.')
    asof = st.date_input('Review date', date(2027, 1, 7) if text.strip() == (ROOT/'demo.txt').read_text().strip() else date.today())
    st.caption('Changes last for this session. Export before replacing notes or closing the app.')
lines = [s.strip() for s in text.splitlines() if s.strip()]
if not lines or len(lines)>200 or len(text)>30000:
    st.warning('Enter 1–200 statements within 30,000 characters.')
    st.stop()
key = hashlib.sha256(text.encode()).hexdigest()
metrics = st.container()
review, report, qa, quality = st.tabs(['Review queue', 'Weekly brief', 'Ask the notes', 'Model checks'])
with review:
    st.caption('Correct any type, add missing details and tick Reviewed. Use YYYY-MM-DD. A blank date stays unresolved.')
    edits = st.data_editor(pd.DataFrame(draft(lines)), key=key, hide_index=True,
        disabled=['ID','Source'], width='stretch',
        column_config={'Type': st.column_config.SelectboxColumn(options=LABELS, required=True),
                       'Source':st.column_config.TextColumn(width='large')})
    rows = edits.fillna('').to_dict('records')
    try:
        actions = register(rows, asof)
    except ValueError:
        st.error('Please correct the date or leave it blank.')
        st.stop()
    st.subheader('Action register')
    table = pd.DataFrame(actions, columns=['ID','Source','Owner','Due','Status'])
    st.dataframe(table, hide_index=True, width='stretch')
    st.caption('Only reviewed actions with an owner and date count as overdue. Check any missing fields separately.')
    buf = io.StringIO()
    writer = csv.writer(buf)
    writer.writerow([*table.columns,'AsOf'])
    for row in actions:
        writer.writerow([("'" + v if isinstance(v,str) and v.lstrip().startswith(('=', '+','-','@')) else v) for v in row]+[asof])
    st.download_button('Export register for Power BI',buf.getvalue().encode('utf-8-sig'),'Actions.csv','text/csv')
with metrics:
    for col, label, value in zip(st.columns(4), ['Draft actions','Awaiting review · all lines','Overdue · verified','Risk flags'],
            [len(actions),sum(not r['Reviewed'] for r in rows),sum(a[-1]=='Overdue' for a in actions),sum(r['Type']=='Risk' for r in rows)]):
        col.metric(label,value)
with report:
    report_lines = [f'Weekly programme brief | {asof}',f"{sum(r['Reviewed'] for r in rows)} of {len(rows)} lines reviewed"]
    for label in ('Risk','Decision','Action','Update'):
        report_lines.append('\n'+label.upper())
        group = [r for r in rows if r['Type']==label and r['Reviewed']]
        if not group:
            report_lines.append('No reviewed entries.')
        for r in group:
            extra = ''
            if label == 'Action':
                status = next(a[-1] for a in actions if a[0]==r['ID'])
                extra = f" | {r['Owner'] or 'Unassigned'} | {r['Due'] or 'Date needed'} | {status}"
            report_lines.append(f"[{r['ID']}] {r['Source']}{extra}")
    brief = '\n'.join(report_lines)
    st.text(brief)
    st.download_button('Download reviewed brief',brief,'Weekly-brief.txt')
with qa:
    question = st.text_input('Search original statements', 'What could delay settlement?')
    evidence = retrieve(lines, question)
    if not evidence:
        st.info('No matching statements.')
    else:
        st.caption('Optional generation uses local Ollama. Check each claim against the excerpts.')
        if st.button('Draft answer with local AI'):
            try:
                st.text(ask(evidence,question))
            except (OSError,ValueError,KeyError):
                st.warning('Local model unavailable. Use the excerpts or see README for setup.')
        for i, t in evidence.items():
            st.text(f'[{i}] {t}')
with quality:
    st.subheader('Where the model missed risks')
    st.write('Two of six risks were labelled as decisions. Review every line, including apparent decisions.')
    st.code((ROOT/'evaluation.txt').read_text(encoding='utf8'))
