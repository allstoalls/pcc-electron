"""Run the recorded native/source corpus against an ordinarily installed wheel."""
from pathlib import Path
import json
reference=json.loads((Path(__file__).resolve().parents[1]/'translation/direct-reference.json').read_text())
import pcc_electron as package
actual=[dict(name=package.clipboardMethodName(i),length=package.clipboardMethodLength(i),text=package.clipboardMethodSource(i),async_=package.clipboardMethodAsync(i)) for i in range(int(package.clipboardMethodCount()))]
actual=[{('async' if k=='async_' else k):v for k,v in item.items()} for item in actual]
assert actual==reference['expected'], [(i,a,e) for i,(a,e) in enumerate(zip(actual,reference['expected'])) if a!=e]
print(reference['package'],reference['calls'],'direct semantics comparisons passed')
