"""Generate self-contained Power BI project definitions with embedded aggregate tables."""
from pathlib import Path
import json,csv
from uuid import uuid5, NAMESPACE_URL
def generate(base):
    root=base/'PowerBI'
    report=root/'Retention.Report'
    model=root/'Retention.SemanticModel'
    pages=report/'definition/pages'
    def save(path,obj):
        path.parent.mkdir(parents=True,exist_ok=True)
        path.write_text(json.dumps(obj,indent=2)+'\n',encoding='utf8')
    def item(kind,schema_version,**fields):
        return {'$schema':f'https://developer.microsoft.com/json-schemas/fabric/item/report/definition/{kind}/{schema_version}/schema.json',**fields}
    save(root/'Retention.pbip',dict(version='1.0',artifacts=[dict(report=dict(path='Retention.Report'))],settings=dict(enableAutoRecovery=True)))
    save(report/'definition.pbir',dict(version='4.0',datasetReference=dict(byPath=dict(path='../Retention.SemanticModel'))))
    save(model/'definition.pbism',dict(version='4.2',settings={}))
    save(report/'definition/version.json',item('versionMetadata','1.0.0',version='2.0.0'))
    theme=dict(name='CY24SU06',reportVersionAtImport=dict(visual='1.8.91',report='2.0.91',page='1.3.91'),type='SharedResources')
    save(report/'definition/report.json',item('report','3.3.0',themeCollection=dict(baseTheme=theme)))
    def read(name):
        with (base/name).open() as f:return list(csv.reader(f))[1:]
    tables=[]
    order=[]
    for i,(name,title,labels,rows) in enumerate([
        ('Cohort','Second purchases',['Eligible buyers','Within 30 days','Within 60 days','Within 90 days'],read('cohorts.csv')),
        ('Segment','Customer value',['Active buyers at cutoff','Inactive over next 90 days','Estimated gross spend (£)','Observed gross spend (£)'],read('segments.csv'))],1):
        labels=[name+" • "+label for label in labels]
        keys=['M1','M2','M3','M4']
        expr='#table(type table ['+name+'=text,'+','.join(k+'=number' for k in keys)+'], {'+','.join('{"'+r[0]+'",'+','.join(r[1:])+'}' for r in rows)+'})'
        columns=[dict(name=k,sourceColumn=k,dataType='double' if k!=name else 'string') for k in [name]+keys]
        measures=[dict(name=label,expression=f"MAX('{name}'[{k}])",formatString='#,0.00' if 'EUR' in label else '0') for label,k in zip(labels,keys)]
        pid=f'{i:020x}'
        order.append(pid)
        save(pages/pid/'page.json',item('page','2.0.0',name=pid,displayName=title,displayOption='FitToPage',height=720,width=1280))
        def projection(key,kind):
            return dict(field={kind:dict(Expression=dict(SourceRef=dict(Entity=name)),Property=key)},queryRef=name+'.'+key,nativeQueryRef=key)
        tables.append(dict(name=name,columns=columns,measures=measures,partitions=[dict(name=name,mode='import',source=dict(type='m',expression=['let','    Source = '+expr,'in','    Source']))]))
        def lit(value):
            return dict(expr=dict(Literal=dict(Value=value)))
        def color(hexcode):
            return dict(solid=dict(color=lit("'"+hexcode+"'")))
        def obj(**kwargs):
            return [dict(properties=kwargs)]
        def emit(j,kind,state,title,x,y,w,h,objects,sort=None):
            vid=f'{10*i+j:020x}'
            container=dict(title=obj(show=lit('true'),text=lit("'"+title+"'"),fontSize=lit('11D'),fontColor=color('#12334A')),
                           border=obj(show=lit('true'),color=color('#D5E2E9'),radius=lit('9D')),
                           background=obj(show=lit('true'),color=color('#FFFFFF'),transparency=lit('0D')))
            query=dict(queryState=state)
            if sort:query['sortDefinition']=dict(sort=[dict(field=sort,direction='Ascending')])
            v=dict(visualType=kind,query=query,visualContainerObjects=container,objects=objects)
            pos=dict(x=x,y=y,width=w,height=h,z=j)
            save(pages/pid/'visuals'/vid/'visual.json',item('visualContainer','2.13.0',name=vid,position=pos,visual=v))
        category=projection(name,'Column')
        titles=[l.split(" • ")[1] for l in labels]
        for j,label in enumerate(labels):
            state=dict(Category=dict(projections=[dict(category,active=True)]),Y=dict(projections=[projection(label,'Measure')]))
            style=dict(labels=obj(show=lit('true'),labelDisplayUnits=lit('1D'),labelPrecision=lit('0L')),
                       categoryAxis=obj(showAxisTitle=lit('false')),valueAxis=obj(showAxisTitle=lit('false')),
                       dataPoint=obj(defaultColor=color(['#23547A','#007972','#537795','#B44D28'][j])))
            emit(j,'clusteredBarChart',state,titles[j],16+630*(j%2),126+296*(j//2),618,284,style,category['field'])
        metric='Repeat within 90 days' if i==1 else 'Inactive within 90 days'
        col='M4' if i==1 else 'M2'
        cards=[('Retail   /   Rohith Goud Gargula','"UCI Online Retail"'),
               ('Selected buyers',f"SUM('{name}'[M1])"),
               (metric,f"""FORMAT(DIVIDE(SUM('{name}'[{col}]),SUM('{name}'[M1])), "0.0%")""")]
        for j,(caption,formula) in enumerate(cards):
            k=name+' KPI '+str(j+1)
            measures.append(dict(name=k,expression=formula))
            emit(4+j,'card',dict(Values=dict(projections=[projection(k,'Measure')])),caption,16+315*j,12,303,101,
                 dict(categoryLabels=obj(show=lit('false')),labels=obj(fontSize=lit('19D'),color=color('#007972'))))
        emit(7,'slicer',dict(Values=dict(projections=[dict(category,active=True)])),name,961,12,303,101,
             dict(data=obj(mode=lit("'Dropdown'")),header=obj(show=lit('false'))))
    save(pages/'pages.json',item('pagesMetadata','1.1.0',pageOrder=order,activePageName=order[0]))
    for table in tables:
        prefix = 'urn:retail:' + table['name']
        table['lineageTag'] = str(uuid5(NAMESPACE_URL, prefix))
        for field in table['columns'] + table['measures']:
            field['lineageTag'] = str(uuid5(NAMESPACE_URL, prefix + ':' + field['name']))
        for column in table['columns']:
            column['summarizeBy'] = 'none'
    metadata = dict(
        culture='en-US', sourceQueryCulture='en-US', tables=tables,
        defaultPowerBIDataSourceVersion='powerBI_V3',
        dataAccessOptions=dict(legacyRedirects=True, returnErrorValuesAsNull=True),
        annotations=[
            dict(name='PBI_QueryOrder', value=json.dumps([t['name'] for t in tables])),
            dict(name='PBI_ProTooling', value='["DevMode"]')
        ])
    save(model/'model.bim',dict(compatibilityLevel=1606,model=metadata))
