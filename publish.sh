#!/bin/bash
# Выпуск: собирает block.html, отправляет в GitHub и прогревает jsDelivr.
# Страница kupdasha.ru/profijoke сама возьмет новую версию при следующем открытии.
set -e
cd "$(dirname "$0")"
python3 build.py
python3 - <<'PY'
import re,subprocess,tempfile,os
s=open('block.html',encoding='utf-8').read()
js=re.search(r'<script>([\s\S]*)</script>',s).group(1)
f=tempfile.NamedTemporaryFile('w',suffix='.js',delete=False,encoding='utf-8');f.write(js);f.close()
subprocess.run(['node','--check',f.name],check=True);os.unlink(f.name)
PY
git add -A
git commit -m "${1:-правки}" || true
git push origin main
SHA=$(git rev-parse HEAD)
for i in 1 2 3 4 5; do
  code=$(curl -s -o /dev/null -w "%{http_code}" "https://cdn.jsdelivr.net/gh/kupdasha/profijoke@$SHA/block.html")
  [ "$code" = "200" ] && break; sleep 4
done
echo "версия $SHA, jsDelivr: $code"
