import sys, json
sys.path.insert(0, r'C:\Users\25108\Documents\deepseek-harness\default-workspace')
import ue_mcp_client as c

c.init()
BP = 'editor_toolset.toolsets.blueprint.BlueprintTools'
G = '/Game/UI/WBP_StartMenu.WBP_StartMenu:StartGame'


def j(r):
    t = c.text_of(r)
    try:
        return json.loads(t)
    except Exception:
        return t


ids = j(c.call(BP, 'find_node_types', {'graph': {'refPath': G}, 'type_id_filter': '', 'context_pins': []}))
ids = ids.get('returnValue', []) if isinstance(ids, dict) else []
print('total', len(ids))


def esc(s):
    return s.encode('unicode_escape').decode('ascii')


wanted = {}
for i in ids:
    low = i.lower()
    if 'removefromparent' in low and 'widget' not in wanted:
        wanted['remove'] = i
    if 'setinputmodegameonly' in low and 'inputmode' not in wanted:
        wanted['inputmode'] = i
    if 'showmousecursor' in low and 'set' in low and 'cursor' not in wanted:
        wanted['cursor'] = i
    if 'getowningplayer' in low and 'owning' not in wanted:
        wanted['owning'] = i

for k, v in wanted.items():
    print(k, '=', esc(v))
    pins = j(c.call(BP, 'get_node_type_pins', {'graph': {'refPath': G}, 'type_id': v}))
    print('   pins:', pins if isinstance(pins, str) else esc(json.dumps(pins, ensure_ascii=False))[:600])
