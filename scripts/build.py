"""Rebuild the gallery offline or check committed files without writing."""
import sys,json,re,collections,hashlib
from pathlib import Path
root=Path(__file__).resolve().parents[1]
rows=json.loads((root/'data/examples.json').read_text())
topics={'veo-3.1':'Veo 3.1','both':'Veo 3.1 + Google Flow','google-flow':'Google Flow'}
assert len(rows)==len({x['id'] for x in rows})==len({x['source_url'].split('/')[-1] for x in rows})==len({x['sha256'] for x in rows})==220
assert collections.Counter(x['topic'] for x in rows)=={'both':46,'google-flow':70,'veo-3.1':104}
assert collections.Counter(x['prompt_status'] for x in rows)=={'verbatim':40,'incomplete':2,'source_only':178}
index={int(x['id'][-3:]):x for x in rows}
nav='?utm_source=github&utm_medium=referral&utm_campaign=awesome-veo-3-1-prompts'
api='https://beatapi.io/veo-3.1-api'+nav
blog='https://beatapi.io/blog/google-flow-api'+nav
docs='https://beatapi.io/docs/api-reference/video-api/veo-3-1'
guide='[REST](https://github.com/BeatAPI/google-flow-api) · [MCP](https://github.com/BeatAPI/google-flow-mcp) · [n8n](https://github.com/BeatAPI/n8n-nodes-google-flow) · [ComfyUI](https://github.com/BeatAPI/comfyui-google-flow)'
files={}
def put(path,body):
 files[path]=body.strip()+'\n'
def summary(x,zh):
 return {'verbatim':['Prompt','原词'],'incomplete':['Partial source','原词残缺'],'source_only':['Source','来源']}[x['prompt_status']][zh]
def tile(x,zh,pre):
 return f"""<td width="33%" valign="top"><a href="{pre}{x['id']}.md"><img src="{x['preview']}" width="100%" alt="{x['title']}" /><br/><b>{x['title']}</b></a><br/>{topics[x['topic']]} · {summary(x,zh)}<br/><a href="{x['source_url']}">{x['author_handle']}</a></td>"""
def grid(items,zh=False,pre=''):
 return '<table>\n'+'\n'.join('<tr>\n'+'\n'.join(tile(x,zh,pre) for x in items[i:i+3])+'\n</tr>' for i in range(0,len(items),3))+'\n</table>'
featured=[index[n] for n in [19,15,13,5,23,16,73,151,387]]
for zh in (False,True):
 alt='[English](README.md)' if zh else '[简体中文](README.zh-CN.md)'
 h1='Veo 3.1 提示词与 Google Flow 视频案例' if zh else 'Veo 3.1 Prompts & Google Flow Video Prompts'
 top=f"""<p align="center"><a href="{api.replace('&','&amp;')}"><img src="./assets/readme-hero.webp" width="100%" alt="Veo 3.1 &amp; Google Flow Prompts by BeatAPI" /></a></p>

# {h1}

[**Veo 3.1 API**]({api}) · [{'全部 220 例' if zh else 'All 220 cases'}](prompts/README.md) · [Google Flow API {'指南' if zh else 'guide'}]({blog}) · [{'40 条原词' if zh else '40 creator prompts'}](prompts/verbatim.md) · {alt}

"""
 top+=('从云端小狐狸到机械表特写，按画面找创作灵感。**220 条社区视频案例**来自 161 位作者，104 条仅提及 Veo 3.1，46 条涉及两者，70 条仅涉及 Google Flow。\n\n点画面看案例，点作者看原帖。40 条附逐字提示词片段，其他案例保留来源。' if zh else 'From a winged fox to a mechanical watch, explore **220 community video cases** from 161 creators. Sources cover Veo 3.1 alone (104), both tools (46) or Google Flow alone (70).\n\nOpen a preview for details or follow the author to the original post. **40 cases** include verbatim prompt excerpts.')+'\n\n'
 top+=grid(featured,zh,'prompts/')+'\n\n'
 top+=('## 按主题浏览' if zh else '## Browse by topic')+'\n\n'+' · '.join(f'[{v} ({sum(x["topic"]==k for x in rows)})](prompts/{k}.md)' for k,v in topics.items())+'\n\n'
 top+=('分组来自原帖文字与采集标签，含演示、工作流及对比。无法据此判断每段视频的实际生成模型。2 条原词残缺，178 条只提供来源，均未补写。' if zh else 'Topic labels follow post text and source tags. Demos, comparisons and workflows are included. The labels cannot establish which model rendered each video. Two incomplete prompts are withheld and 178 entries have source links only.')+'\n\n'
 top+=('## 尝试生成一段 8 秒视频\n\n用上方原词时，请先确认使用权和参考素材。以下为 BeatAPI 的 Veo 3.1 单条含音频报价，按美元计，核对日期为 2026-12-25。' if zh else '## Try an eight-second shot\n\nCheck reuse rights and any reference inputs before adapting a prompt. BeatAPI prices below are for one eight-second Veo 3.1 clip with audio in USD, checked December 25, 2026.')+f"""

| Veo 3.1 | 720p | 1080p | 4K |
|---|---:|---:|---:|
| Lite | $0.15 | $0.25 | $0.75 |
| Fast | $0.30 | $0.40 | $0.90 |

[API {'文档' if zh else 'reference'}]({docs}) · [Live pricing](https://api.beatapi.io/v1/pricing) · {guide}

"""
 top+='BeatAPI 提供独立的 Google Flow API 替代方案。此处仅整理作者分享，未复跑原项目。作品、预览与提示词的权利归各创作者所有。更正署名或申请移除请见[说明](CONTRIBUTING.md)。' if zh else 'BeatAPI offers an independent Google Flow API alternative. We did not rerun these projects. Creators retain rights to their media and prompts. See [credits, corrections and removal](CONTRIBUTING.md).'
 put('README.zh-CN.md' if zh else 'README.md',top)
for k,v in [*topics.items(),('verbatim','Creator prompt excerpts')]:
 items=[x for x in rows if (x['topic']==k or x['prompt_status']==k)]
 put('prompts/'+k+'.md',f'# {v} · {len(items)}\n\n[Gallery](../README.md) · [Index](README.md)\n\n'+grid(items))
put('prompts/README.md','# All 220 video cases\n\n[Gallery](../README.md) · [Creator prompts](verbatim.md)\n\n|Preview subject|Topic|Available|Source|\n|---|---|---|---|\n'+'\n'.join(f"|[{x['title']}]({x['id']}.md)|{topics[x['topic']]}|{summary(x,False)}|[{x['author_handle']}]({x['source_url']})|" for x in rows))
for x in rows:
 k=x['id']
 assert re.fullmatch('gf-veo31-[0-9]{3}',k)
 assert x['preview']==f"https://cdn.beatapi.io/prompt-gallery/veo-3-1/{k}-{x['sha256'][:12]}.webp"
 assert re.fullmatch(r'https://x\.com/'+re.escape(x['author_handle'][1:])+r'/status/[0-9]+',x['source_url'],re.I)
 assert bool(x['prompt_parts'])==(x['prompt_status']=='verbatim')
 note='Possible comparison. Verify the model in the original post. · 可能包含对比，请以原帖为准。' if x['possible_comparison'] else 'Source topic only. Actual generation settings have not been independently verified. · 主题来自原帖，生成参数未经独立验证。'
 page=f"""# {x['title']}

[{x['author_handle']}]({x['source_url']}) · {x['posted_at'][:10]} UTC · {topics[x['topic']]}

[![{x['title']}]({x['preview']})]({x['source_url']})

{note}

"""
 if x['prompt_parts']:
  page+='## Original prompt excerpts · 作者原词\n\nVerbatim text, including original punctuation. · 保留原标点，使用前请确认授权。\n\n'
  for p in x['prompt_parts']:
   assert '```' not in p['text']
   page+=f"**{p['role'].replace('_',' ').capitalize()}**\n\n```text\n{p['text']}\n```\n\n"
 else:page+=('Incomplete prompt withheld. · 原文残缺，未收录提示词。' if x['prompt_status']=='incomplete' else 'Source only. No prompt transcribed. · 仅提供来源，未摘录提示词。')+'\n\n'
 put('prompts/'+k+'.md',page+f"[Veo 3.1 API]({api}) · [Google Flow API guide]({blog}) · [All cases](README.md) · [Gallery](../README.md)")
assert set(sys.argv[1:]) <= {'--check'}
for path,body in files.items():
 p=root/path
 if '--check' in sys.argv:assert p.read_text()==body,path
 else:p.write_text(body)
assert set(p.name for p in (root/'prompts').glob('*.md'))=={k.split('/')[-1] for k in files if k.startswith('prompts/')}
print('Verified',len(rows),'cases and',len(files),'pages')
