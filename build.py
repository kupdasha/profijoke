#!/usr/bin/env python3
"""Собирает block.html из index.html: все между метками pj:start и pj:end, без макета формы.
block.html подтягивает загрузчик на Тильде (tilda-loader.txt). Запуск: python3 build.py"""
import os,time
ROOT=os.path.dirname(os.path.abspath(__file__))
s=open(os.path.join(ROOT,'index.html'),encoding='utf-8').read()
a=s.index('<!-- pj:start');a=s.index('-->',a)+3;b=s.index('<!-- pj:end')
blk=s[a:b].strip()
i=blk.index('<!-- preview:form');j=blk.index('<!-- /preview:form -->')+len('<!-- /preview:form -->')
blk=blk[:i].rstrip()+'\n'+blk[j:].lstrip('\n')
assert 'onsubmit' not in blk,'в блоке остался макет формы'
assert blk.count('<script>')==1 and 'id="pj"' in blk
# метка сборки: по ней видно, какая версия сейчас на сайте (window.PJ_BUILD)
blk=blk.replace('<script>\n(function(){','<script>\nwindow.PJ_BUILD="'+time.strftime('%d.%m.%Y %H:%M')+'";\n(function(){',1)
assert 'PJ_BUILD' in blk
open(os.path.join(ROOT,'block.html'),'w',encoding='utf-8').write(blk+'\n')
print('block.html:',len(blk.encode('utf-8')),'байт')

# текст для поисковиков и нейросетей (seo.html) — в загрузчик, между метками
import re
ld=open(os.path.join(ROOT,'tilda-loader.txt'),encoding='utf-8').read()
seo=open(os.path.join(ROOT,'seo.html'),encoding='utf-8').read().strip()
assert '<script' not in seo
ld2=re.sub(r'<!-- seo -->[\s\S]*?<!-- /seo -->',lambda m:'<!-- seo -->\n'+seo+'\n<!-- /seo -->',ld)
assert ld2.count('<!-- seo -->')==1
if ld2!=ld:
    open(os.path.join(ROOT,'tilda-loader.txt'),'w',encoding='utf-8').write(ld2)
    print('tilda-loader.txt обновлен: его нужно заново вставить в блок на Тильде')
