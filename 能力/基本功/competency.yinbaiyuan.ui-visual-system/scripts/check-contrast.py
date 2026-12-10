#!/usr/bin/env python3
"""Explicit opaque-sRGB color-pair contrast calculator; not an accessibility audit."""
import argparse,json,re,sys

def luminance(value):
    if not isinstance(value,str) or not re.fullmatch(r"#[0-9a-fA-F]{6}",value):
        raise ValueError("Only explicit opaque #RRGGBB sRGB colors are supported; resolve alpha/gradients/images first")
    rgb=[int(value[n:n+2],16)/255 for n in (1,3,5)]
    linear=[c/12.92 if c<=0.04045 else ((c+0.055)/1.055)**2.4 for c in rgb]
    return sum(v*w for v,w in zip(linear,(0.2126,0.7152,0.0722)))

def main():
    parser=argparse.ArgumentParser(description=__doc__,epilog='Input: {"pairs":[{"id":"body","foreground":"#121A2B","background":"#FFFFFF","required":4.5}]}. Caller chooses appropriate required ratio; font size, alpha compositing and whole-product compliance are not inferred.')
    parser.add_argument('--input',required=True,help='JSON input file; use - for stdin')
    args=parser.parse_args()
    try:
        data=json.load(sys.stdin if args.input=='-' else open(args.input,encoding='utf-8'))
        if not isinstance(data,dict):raise ValueError('input must be a JSON object')
        pairs=data.get('pairs')
        if not isinstance(pairs,list) or not pairs:raise ValueError('pairs must be a nonempty list')
        rows=[]
        for pair in pairs:
            a,b=luminance(pair['foreground']),luminance(pair['background'])
            ratio=(max(a,b)+0.05)/(min(a,b)+0.05)
            required=pair['required']
            if isinstance(required,bool) or not isinstance(required,(int,float)) or not 1<=required<=21:raise ValueError('required must be between 1 and 21')
            rows.append({**pair,'ratio':round(ratio,4),'passed':ratio>=required})
        print(json.dumps({'ok':True,'scope':'explicit opaque sRGB pairs only','results':rows},ensure_ascii=False,indent=2))
        return 0 if all(r['passed'] for r in rows) else 1
    except (ValueError,KeyError,TypeError,OSError,json.JSONDecodeError) as exc:
        print(json.dumps({'ok':False,'error':str(exc)},ensure_ascii=False));return 2
if __name__=='__main__':raise SystemExit(main())
